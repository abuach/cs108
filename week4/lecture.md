---
marp: true
theme: default
paginate: true
backgroundColor: #ffffff
color: #1e1e2e
style: |
  :root {
    --color-bg: #1e1e2e;
    --color-fg: #cdd6f4;
    --color-accent: #89b4fa;
    --color-accent2: #a6e3a1;
    --color-accent3: #f38ba8;
    --color-muted: #6c7086;
    --color-surface: #313244;
  }
  section {
    font-family: 'Segoe UI', sans-serif;
    padding: 50px 60px;
  }
  h1 {
    color: #7c3aed;
    font-size: 2em;
    border-bottom: 3px solid #7c3aed;
    padding-bottom: 10px;
  }
  h2 {
    color: #2563eb;
    font-size: 1.5em;
  }
  code {
    background: #f3f4f6;
    border-radius: 6px;
    padding: 2px 6px;
  }
  pre {
    background: #f3f4f6;
    border-left: 4px solid #7c3aed;
    border-radius: 8px;
    padding: 20px;
  }
  pre code {
    background: transparent;
    padding: 0;
    color: #1e1e2e;
    font-size: 0.85em;
  }
  .highlight {
    color: #16a34a;
    font-weight: bold;
  }
  section.lead h1 {
    font-size: 2.8em;
    text-align: center;
    border: none;
  }
  section.lead p {
    text-align: center;
    font-size: 1.2em;
    color: #2563eb;
  }
  section.question h1 {
    font-size: 1.6em;
    text-align: center;
    border: none;
    color: #b45309;
  }
  section.question {
    background: #ffffff;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
  }
  section.question p {
    font-size: 1.15em;
    color: #2563eb;
    max-width: 75%;
  }
  section.divider h1 {
    font-size: 2.4em;
    text-align: center;
    border: none;
    color: #7c3aed;
  }
  section.divider {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
  }
  section.divider p {
    color: #2563eb;
    font-size: 1.2em;
  }
  ul li {
    margin-bottom: 10px;
    line-height: 1.5;
  }
  .two-col {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 30px;
  }
  .box {
    background: #f3f4f6;
    border-radius: 10px;
    padding: 20px;
  }
  .callout {
    background: #f9fafb;
    border-left: 4px solid #f43f5e;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
  }
  .success {
    background: #f9fafb;
    border-left: 4px solid #16a34a;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
  }
  .hljs-string, .hljs-doctag { color: #16a34a; }
  .hljs-number, .hljs-literal { color: #d97706; }
  .hljs-keyword, .hljs-built_in { color: #7c3aed; }
  .hljs-comment { color: #6b7280; font-style: italic; }
  .hljs-title, .hljs-attr { color: #0284c7; }
  table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
  }
  th {
    background: #7c3aed;
    color: #ffffff;
    font-weight: bold;
    padding: 10px 16px;
    text-align: left;
  }
  td {
    background: #f3f4f6;
    color: #1e1e2e;
    padding: 9px 16px;
    border-bottom: 1px solid #e5e7eb;
  }
  tr:last-child td { border-bottom: none; }
  tr:nth-child(even) td { background: #e5e7eb; }
  blockquote {
    background: #f9fafb;
    border-left: 4px solid #f43f5e;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
    color: #1e1e2e;
  }
  blockquote p { margin: 0; }
---

<!-- _class: title -->

# Sound Programming
## Music from Math

CS 108 — The Art and Practice of Computer Science

---

## What Is Sound?

Sound is **air pressure changing over time**

A speaker pushes air → pressure wave → your eardrum

A microphone measures pressure → **numbers**

---

## Sound Is Just Numbers

```python
import sounddevice as sd
import numpy as np

SR = 44100          # 44,100 samples per second
t  = np.linspace(0, 1, SR)
wave = 0.3 * np.sin(2 * np.pi * 440 * t)

sd.play(wave, SR)
```

That's it. A numpy array. Played as audio.

---

## The Sine Wave

The simplest possible sound:

$$y(t) = A \sin(2\pi f t)$$

- **A** = amplitude (volume)
- **f** = frequency (pitch)
- **t** = time

440 Hz → the note A4. Concert pitch. Every orchestra tunes to this.

---

## Frequency = Pitch

| Frequency | Note | Sounds like |
|-----------|------|-------------|
| 220 Hz | A3 | low |
| 440 Hz | A4 | middle |
| 880 Hz | A5 | high |
| 1760 Hz | A6 | very high |

Each doubling = **one octave up**

Same note, different register — your ear hears the relationship

---

## Waveform Shape = Timbre

Same frequency. Very different sound.

```
sine     ∿∿∿∿   smooth, pure
square   ⊓⊔⊓⊔   buzzy, harsh
saw      /|/|   bright, aggressive
triangle /\/\   soft, hollow
```

**Timbre** is why a piano and a violin sound different on the same note

---

## Why? Harmonics.

Every non-sine wave is actually **many sine waves added together**

A sawtooth at 440 Hz contains:
- 440 Hz (fundamental) at full volume
- 880 Hz at ½ volume
- 1320 Hz at ⅓ volume
- 1760 Hz at ¼ volume
- ...

More harmonics → richer, more complex sound

---

## Envelopes: Sound Has a Shape in Time

A raw sine wave starts and stops **instantly** — it sounds wrong

Real sounds have a **contour over time**:

```
amplitude
    │    /\
    │   /  \___________
    │  /               \
    │ /                 \
    └──────────────────── time
       A   D   S       R
```

**Attack · Decay · Sustain · Release**

---

## ADSR in Code

```python
def adsr(duration, attack=0.01, decay=0.1,
                   sustain=0.7, release=0.1):
    n   = int(SR * duration)
    env = np.zeros(n)
    a, d, r = int(SR*attack), int(SR*decay), int(SR*release)
    s = n - a - d - r

    env[:a]        = np.linspace(0, 1, a)
    env[a:a+d]     = np.linspace(1, sustain, d)
    env[a+d:a+d+s] = sustain
    env[a+d+s:]    = np.linspace(sustain, 0, r)
    return env
```

Multiply any wave by this → instant instrument feel

---

## Composition = Array Operations

A **note** → short wave × envelope

A **chord** → multiple notes *added* together

A **melody** → notes *concatenated* in sequence

```python
melody = np.concatenate([note(440, 0.4),
                         note(494, 0.4),
                         note(523, 0.4)])
```

No MIDI. No files. Just arrays.

---

## The Western Scale

12 equal steps per octave. Each step multiplies frequency by:

$$2^{1/12} \approx 1.0595$$

```python
def semitones(base, steps):
    return base * (2 ** (steps / 12))

# A minor scale from A3 (220 Hz)
steps  = [0, 2, 3, 5, 7, 8, 10, 12]
melody = np.concatenate([
    note(semitones(220, s), 0.4) for s in steps
])
```

You don't need to memorize note names — just ratios

---

## Effects = Array Transformations

| Effect | What it does mathematically |
|--------|----------------------------|
| Echo | add delayed copy of signal |
| Reverb | add *many* random delayed copies |
| Distortion | amplify then hard-clip |
| Low-pass filter | remove high frequencies |

Every "vintage warmth" plugin in a $500 DAW is array math

---

## Distortion: Clip the Wave

```python
def distort(wave, gain=10.0, clip=0.3):
    driven = wave * gain
    return np.clip(driven, -clip, clip)
```

```
clean:    ∿∿∿∿    smooth peaks
clipped:  ⊓⊔⊓⊔    flattened tops → square-like → buzzy
```

This is literally what happens when a guitar amp is *overdriven*

---

## Low-Pass Filter: Muffle the Sound

```python
from scipy.signal import butter, lfilter

def lowpass(wave, cutoff_hz=800):
    b, a = butter(4, cutoff_hz / (SR/2), btype='low')
    return lfilter(b, a, wave)
```

Cut everything above 800 Hz → sounds like music through a wall

Cut at 3000 Hz → sounds like a phone call

---

## The Big Idea

| Layer | Tool |
|-------|------|
| **Synthesis** | sine waves + harmonics + ADSR |
| **Composition** | concatenate + add arrays |
| **Effects** | transform arrays mathematically |

Every sound you've ever heard is a pressure wave.
Every pressure wave is a function.
Every function is *code.*

---

## In the Lab Today

1. **Part 1** — build sine waves, explore waveforms, shape with ADSR
2. **Part 2** — sequence notes into a scale, build chords, make a beat
3. **Part 3** — apply echo, reverb, distortion, and filtering

---

<!-- _class: title -->

*open `sound_base.py` and run the test tone first*