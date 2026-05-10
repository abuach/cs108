import ollama
import json
import numpy as np
import re
from synth import play, save, note, midi_to_freq

# Configure your server URL here
SERVER_HOST = 'http://ollama.cs.wallawalla.edu:11434'
client = ollama.Client(host=SERVER_HOST)

SYSTEM = """You are a music composer. When asked to compose,
respond ONLY with a valid JSON array. No explanation, no markdown,
no code blocks. Each element must have exactly these fields:
  "note"     : MIDI note number (integer, 48-84)
  "duration" : note length in seconds (float, 0.1-1.0)
  "velocity" : volume 0-127 (integer)

Example of valid output:
[{"note":60,"duration":0.4,"velocity":80},{"note":62,"duration":0.3,"velocity":70}]"""

def ask_ollama(prompt):
    print(f"Asking Ollama: {prompt}")
    response = client.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user",   "content": prompt},
        ]
    )
    return response["message"]["content"]

def parse_json(text):
    text  = re.sub(r"```[a-z]*", "", text).strip()
    match = re.search(r"\[.*\]", text, re.DOTALL)
    if not match:
        raise ValueError(f"No JSON array found in:\n{text}")
    return json.loads(match.group())

def render(notes, waveform='sine'):
    fragments = []
    for n in notes:
        freq = midi_to_freq(int(n["note"]))
        dur  = float(n["duration"])
        amp  = float(n["velocity"]) / 127 * 0.4
        frag = note(freq, dur, amplitude=amp, waveform=waveform)
        fragments.append(frag)
    # Concatenate safely — trim each fragment to its own length
    return np.concatenate([f.flatten() for f in fragments])

prompts = [
    "Compose a gentle 12-note lullaby melody in C major.",
    "Compose a 16-note tense, minor-key melody that builds in intensity.",
    "Compose a 14-note melody that sounds like walking through a forest.",
]

for prompt in prompts:
    raw = ask_ollama(prompt)
    print(f"Raw response:\n{raw}\n")
    try:
        notes = parse_json(raw)
        print(f"Parsed {len(notes)} notes.")
        wave  = render(notes, waveform='sine')
        play(wave)
        filename = prompt[:20].replace(" ", "_") + ".wav"
        save(wave, filename)
    except Exception as e:
        print(f"Error: {e}")