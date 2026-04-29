---
marp: true
theme: default
paginate: true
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
    background: var(--color-bg);
    color: var(--color-fg);
    font-family: 'Segoe UI', Arial, sans-serif;
    padding: 48px 64px;
  }
  h1 {
    color: var(--color-accent);
    font-size: 2em;
    border-bottom: 2px solid var(--color-accent);
    padding-bottom: 12px;
  }
  h2 {
    color: var(--color-accent);
    font-size: 1.5em;
  }
  h3 {
    color: var(--color-accent2);
    font-size: 1.15em;
    margin-bottom: 4px;
  }
  code {
    background: var(--color-surface);
    color: var(--color-accent2);
    border-radius: 4px;
    padding: 2px 6px;
    font-size: 0.92em;
  }
  pre {
    background: var(--color-surface);
    border-left: 4px solid var(--color-accent);
    border-radius: 6px;
    padding: 20px 24px;
  }
  pre code {
    background: none;
    padding: 0;
    font-size: 0.85em;
    color: var(--color-fg);
  }
  ul, ol {
    margin-top: 8px;
  }
  li {
    margin-bottom: 10px;
    line-height: 1.5;
  }
  strong {
    color: var(--color-accent2);
  }
  em {
    color: var(--color-accent3);
  }
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.9em;
  }
  th {
    background: var(--color-surface);
    color: var(--color-accent);
    padding: 10px 14px;
    text-align: left;
  }
  td {
    padding: 8px 14px;
    border-bottom: 1px solid var(--color-surface);
  }
  section.title {
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
  section.title h1 {
    font-size: 2.4em;
    border: none;
  }
  section.title p {
    color: var(--color-muted);
    font-size: 1em;
    margin-top: 8px;
  }
  section.big-quote {
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
  section.big-quote h2 {
    font-size: 1.9em;
    border: none;
    color: var(--color-fg);
    line-height: 1.4;
  }
  section.big-quote p {
    color: var(--color-muted);
    margin-top: 16px;
  }
---

<!-- _class: title -->

# Streamlit
## Python on the Web

CS 108 — The Art and Practice of Computer Science

---

<!-- _class: big-quote -->

## Every script you've written this quarter lives on your machine.

Nobody else can run it without Python, your files, and your terminal.

---

## Streamlit Changes That

One command turns a Python script into a **web app**:

```bash
streamlit run app.py
```

- Runs in any browser
- No HTML, no JavaScript, no server config
- Just Python

The person you share it with clicks a link. That's it.

---

## The Mental Model

Streamlit has one rule that surprises everyone:

> **The entire script reruns top-to-bottom on every interaction**

Slider moves → reruns. Button clicked → reruns. File uploaded → reruns.

This sounds wasteful. It means your app is **always in sync** with its inputs.
No manual refresh logic. No state synchronization bugs.

---

## Your First App

```python
import streamlit as st

st.title("Hello, World")
st.write("This is a **web app** written in Python.")

name = st.text_input("What is your name?")
st.write(f"Hello, {name}!")
```

```bash
streamlit run app.py
```

That's a real, interactive web app in five lines.

---

## Widgets → Variables

Every widget returns a value. That value is just a Python variable.

```python
age   = st.slider("Age", 1, 100, 20)
color = st.color_picker("Pick a color", "#89b4fa")
agree = st.checkbox("I agree")

st.write(f"You are {age} years old.")
if agree:
    st.success("Great!")
```

Widget changes → script reruns → variable has new value → output updates.

No callbacks. No event handlers. Just variables.

---

## Layout: Columns and Sidebar

```python
# Split into columns
col1, col2 = st.columns(2)
with col1:
    st.write("Left side")
with col2:
    st.write("Right side")

# Move controls out of the way
with st.sidebar:
    threshold = st.slider("Threshold", 0, 100, 50)
```

**Sidebar pattern:** controls on the left, output on the right.
Every good Streamlit app uses this.

---

## The Rerun Problem

Script reruns on every interaction. Local variables reset.

```python
count = 0                    # resets every rerun ❌

if st.button("Increment"):
    count += 1               # always goes to 1
```

**Session state** persists values across reruns:

```python
if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Increment"):
    st.session_state.count += 1

st.write(st.session_state.count)   # ✓ persists
```

---

## Caching Expensive Work

`@st.cache_data` runs the function **once**, then returns the cached result on every rerun.

```python
@st.cache_data
def load_data():
    # slow database query, large file read, API call...
    return pd.read_csv("big_file.csv")

df = load_data()   # fast on every rerun after the first
```

Without caching: data reloads every time a slider moves.
With caching: data loads once, interactions stay fast.

---

## Data Tools

Streamlit has first-class support for data display:

```python
st.dataframe(df)                   # interactive sortable table
st.bar_chart(df["column"])         # instant bar chart
st.map(df[["lat", "lon"]])         # instant world map
st.metric("Population", "8B", "+1%")   # KPI card
```

No matplotlib required for basic charts. One line each.

---

## Matplotlib Inside Streamlit

For custom visuals, render a figure and pass it to `st.pyplot`:

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 1, 3])

st.pyplot(fig)
plt.close(fig)    # always close — prevents memory leaks
```

This is how we render generative art today.

---

## Three Art Styles

Today's app generates three parametric visuals — all math, no images:

| Style | Core idea |
|---|---|
| **Noise Field** | Layered sine waves + domain warping |
| **Spiral System** | Logarithmic spirals with noise |
| **Lissajous** | Two oscillators at different frequencies |

Each is controlled entirely by sliders. Every parameter change = a new piece.

---

## Noise Field

Layered sine waves at increasing frequencies, decreasing amplitudes:

```python
for i in range(1, octaves + 1):
    freq = 2 ** i
    amp  = 1.0 / i
    field += amp * np.sin(freq * X) * np.cos(freq * Y)
```

More octaves → finer detail. Same principle as audio harmonics.

**Domain warping:** feed the field back into itself
→ organic, flowing texture

---

## Lissajous Figures

```python
x = np.sin(a * t + delta)
y = np.sin(b * t)
```

Two sine waves — one drives x, one drives y.

- Integer ratio A:B → **closed curve**
- Phase shift δ → **rotates** the figure
- A=1, B=1, δ=π/2 → **circle**

Discovered in 1857. Still beautiful.

---

## Sharing Your App

```bash
# Local — just you
streamlit run art_app.py

# Public — anyone with a link:
# 1. Push to GitHub
# 2. share.streamlit.io → connect repo → Deploy
```

Free hosting. Public URL. No server to manage.

A live Streamlit app is something you can **demo in a job interview**.

---

## What You're Building Today

| Part | Concept |
|---|---|
| 1 | Hello Streamlit, widgets, the rerun model |
| 2 | Data dashboard — cities dataset, charts, map |
| 3 | Columns, tabs, session state |
| 4 | Generative art app — noise, spirals, Lissajous |
| 5 | Download button + optional deploy |

---

<!-- _class: title -->

# Let's build something shareable

`pip install streamlit matplotlib numpy pandas`