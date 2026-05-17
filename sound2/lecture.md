---
marp: true
theme: default
paginate: true
style: |
  :root {
    --color-bg: #faf9f6;
    --color-text: #1e1e2e;
    --color-accent: #5b6af0;
    --color-accent2: #e05c7a;
    --color-muted: #6b7280;
    --color-code-bg: #f0eff9;
    --color-highlight: #ffe066;
  }

  section {
    background: var(--color-bg);
    color: var(--color-text);
    font-family: 'Segoe UI', system-ui, sans-serif;
    font-size: 1.45rem;
    padding: 52px 64px;
  }

  h1 {
    color: var(--color-accent);
    font-size: 2rem;
    margin-bottom: 0.3em;
    border-bottom: 3px solid var(--color-accent);
    padding-bottom: 0.2em;
  }

  h2 {
    color: var(--color-accent2);
    font-size: 1.55rem;
    margin-bottom: 0.25em;
  }

  h3 {
    color: var(--color-muted);
    font-size: 1.1rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.07em;
  }

  code {
    background: var(--color-code-bg);
    color: #3730a3;
    padding: 0.1em 0.35em;
    border-radius: 4px;
    font-size: 1.12em;
  }

  pre {
    background: var(--color-code-bg);
    border-left: 4px solid var(--color-accent);
    border-radius: 6px;
    padding: 1em 1.2em;
    font-size: 0.85rem;
  }

  pre code {
    background: none;
    padding: 0;
    color: #1e1e2e;
  }

  ul {
    padding-left: 1.4em;
  }

  li {
    margin-bottom: 0.4em;
    line-height: 1.55;
  }

  mark {
    background: var(--color-highlight);
    padding: 0 0.2em;
    border-radius: 3px;
  }

  .big {
    font-size: 3.5rem;
    text-align: center;
    line-height: 1.2;
  }

  .caption {
    font-size: 0.8rem;
    color: var(--color-muted);
    text-align: center;
    margin-top: 0.3em;
  }

  .two-col {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2em;
  }

  .box {
    background: var(--color-code-bg);
    border-radius: 8px;
    padding: 0.8em 1.1em;
    border-left: 4px solid var(--color-accent);
  }

  .box-pink {
    background: #fff0f3;
    border-left: 4px solid var(--color-accent2);
    border-radius: 8px;
    padding: 0.8em 1.1em;
  }

  section.title {
    display: flex;
    flex-direction: column;
    justify-content: center;
    text-align: center;
  }

  section.title h1 {
    font-size: 2.6rem;
    border: none;
  }

  section.title h2 {
    color: var(--color-muted);
    font-size: 1.2rem;
    font-weight: 400;
  }

  footer {
    font-size: 0.72rem;
    color: var(--color-muted);
  }
---

<!-- _class: title -->

# Week 7: Seeing and Composing Music
## CS 108 — The Art and Practice of Computer Science
### Walla Walla University

---

# Where we've been

Previously, you *made* sound with math, sine waves, envelopes, noise.


<br>

<div class="big">→ Today we *see* sound and *compose* it.</div>

---

# Two new ideas

This lab has:

<div class="two-col">
<div class="box">

**Seeing sound**
Turn audio into a live picture that reacts to the music as it plays.

</div>
<div class="box">

**Composing with rules (and AI)**
Write rules that generate music automatically — including asking an LLM to compose for you.

</div>
</div>

<br>

Both use the same toolset we already have: **arrays of numbers**.

---

# What is a frequency?

Any sound you hear is air vibrating. Low sounds vibrate **slowly** (bass). High sounds vibrate **quickly** (treble).

<br>

> A note at 440 Hz means the air is vibrating **440 times per second**. That's the A above middle C.

<br>

Most sounds aren't one frequency — they're dozens mixed together simultaneously.

---

# Seeing frequencies: the FFT

**FFT** stands for Fast Fourier Transform. Here's what it actually does:

<br>

<div class="box">

You hand it a short chunk of audio. It hands back a list of numbers — one per frequency — saying *how much of each frequency is present right now*.

</div>

<br>

Run that 60 times per second, draw the results as bars, and you have a **visualizer**.

---

# Why the bars bounce

The bars aren't random. They bounce because the music changes.

- A **kick drum** hits → the left bars (bass) spike
- A **hi-hat** ticks → the right bars (treble) spike
- A **chord** rings → multiple bars light up at once

<br>

<div class="box-pink">

The FFT doesn't know anything about music. It just counts frequencies. The musical structure was already *in* the audio.

</div>

---

# Log spacing: how our ears work

Here's something subtle in the visualizer code:

```python
freqs = np.logspace(np.log10(20), np.log10(sr / 2), NUM_BARS + 1)
```

<br>

This spreads the bars **logarithmically**: meaning low frequencies get more bars, high frequencies fewer.

<br>

That's exactly how human ears work. The difference between 100 Hz and 200 Hz sounds the same as the difference between 1000 Hz and 2000 Hz — even though one gap is 100 Hz and the other is 900 Hz.

---

# Part 2: MIDI — instructions, not sound

<br>

> **MIDI is not audio.** It contains no sound at all.

<br>

A MIDI file is a list of **instructions**: play note 60, at volume 80, for half a second. A synthesizer reads those instructions and produces sound.

Think of sheet music. The paper makes no noise. It tells a musician what to play.

---

# MIDI note numbers

Every note has a number. Middle C = 60.

| Number | Note | Frequency |
|---|---|---|
| 60 | Middle C | 261 Hz |
| 69 | A (concert) | 440 Hz |
| 72 | C (one octave up) | 523 Hz |

<br>

Each step up = one semitone. 12 steps = one octave.

---

# Algorithmic composition

Instead of writing notes by hand, you write **rules** that choose notes for you.

<br>

```python
# Walk randomly through a scale
step = random.choice([-1, 0, 1])
note = scale[current + step]
```

<br>

This produces a melody that's different every run — but always stays in key, because it can only pick notes from the scale.

---

# Part 3: Euclidean rhythms

A surprising discovery: many traditional rhythms from West Africa, Cuba, and Brazil come from one simple idea —

<br>

<div class="box">

**Distribute k beats as evenly as possible across n slots.**

</div>

<br>

3 beats in 8 slots: `[1, 0, 0, 1, 0, 0, 1, 0]` — the Cuban tresillo.

The algorithm doesn't know about culture. It just spaces things evenly. That happens to sound good.

---

# Why does even spacing sound musical?

<br>

Think about it this way: if you had to tap three times in 8 beats, where would you put them?

You'd probably spread them out — not `[1, 1, 1, 0, 0, 0, 0, 0]`.

<br>

Ears prefer rhythms that aren't *too* clumped or *too* sparse. Even distribution is the mathematical description of that preference.

---

# Part 4: Conway's Game of Life → music

You may have seen **Conway's Game of Life** before. A grid of cells, each alive or dead. Each step:

- A living cell with 2–3 neighbors **survives**
- A dead cell with exactly 3 neighbors **comes alive**
- Everything else **dies**

From two rules, complex patterns emerge.

---

# The musical mapping

<br>

We turn the grid into a piano roll:

<div class="two-col">
<div class="box">

**Rows** = pitches

Row 0 is the lowest note. Row 15 is the highest.

</div>
<div class="box">

**Columns** = time steps

Each column is one beat. We scan left to right.

</div>
</div>

<br>

A living cell at row `r`, column `t` means: **play that pitch at that moment**.

---

# The AI section: a key insight

LLMs are trained on text. A *lot* of text — including:

- Music theory textbooks
- Sheet music notation files
- MIDI descriptions
- ABC notation (a text format for folk music)
- Code that generates sound

<br>

<div class="box-pink">

The model has never heard a single note. But it has read millions of words *describing* music. That's enough to compose.

</div>

---

# Three ways to ask an LLM to compose

<div class="two-col">
<div>

**Model 1: JSON**
Ask for a list of note numbers and durations. Python parses the list and plays it.

**Model 2: ABC notation**
Ask for sheet music in a text format. Python converts it to MIDI and plays it.

</div>
<div class="box-pink">

**Model 3: Code**
Ask for Python code that generates a waveform. Python runs the code.

The most flexible. Also the most likely to fail.

</div>
</div>

---

# What is ABC notation?

ABC is a way to write music as plain text. It was invented in the 1980s for folk tunes.

```
X:1
T:Simple Tune
M:4/4
L:1/8
K:G
G2 AB c2 BA | G4 D4 |
```

- `G`, `A`, `B` = note names
- `G2` = hold G for 2 units
- `z` = rest
- `|` = bar line
- `K:G` = key of G major

LLMs know ABC well because there's a huge corpus of it online.

---

# The pipeline

Every AI model follows the same steps:

<br>

```
1. Send a prompt to Ollama
2. Get text back (JSON, ABC, or code)
3. Parse the text into something Python understands
4. Render it as audio and play it
```

<br>

The models differ only in **step 2 and 3** — what format you ask for.

---

# Why format matters so much

The same LLM, asked different ways:

<div class="two-col">
<div class="box">

**Tight format (JSON)**
Output is predictable. Easy to parse. Less flexible musical structure.

</div>
<div class="box">

**Rich format (ABC)**
Output encodes key, meter, phrasing. Harder to parse. Much more flexible.

</div>
</div>

<br>

Prompting is not just *what* you ask: it's *what shape* you ask for.

---

# What you're really learning

<div class="two-col">
<div>

**On the surface:**
- FFT and frequency visualization
- MIDI and algorithmic composition
- Euclidean rhythms
- Cellular automata
- Three LLM-to-audio pipelines

</div>
<div class="box-pink">

**Underneath:**
- Arrays as representation
- Rules as creativity
- Emergence from simple constraints
- Format as a lever for controlling AI output

</div>
</div>

---

<!-- _class: title -->

# Lab time!
## https://github.com/abuach/108students/tree/main/labs

---

*CS 108 — The Art and Practice of Computer Science*
*Walla Walla University*