# CS 108 Lab — Streamlit: Python on the Web

**Name:** _______________________________ **Date:** _____________

---

## Overview

Every Python script you have written this quarter lives on your machine. Nobody else can
use it without installing Python, cloning your files, and running it themselves.

**Streamlit** changes that. It turns a Python script into a web app — with sliders,
buttons, file uploaders, and live charts — that runs in any browser. No HTML. No
JavaScript. No server configuration. Just Python.

By the end of this lab you will have built a shareable generative art web app driven by
interactive controls.

**Install once:**

```bash
pip install streamlit matplotlib numpy pandas
```

**Run any Streamlit app:**

```bash
streamlit run my_app.py
```

Streamlit opens a browser tab automatically at `http://localhost:8501`.

---

## How Streamlit Works

Streamlit has one unusual rule that surprises everyone at first:

> **The entire script reruns from top to bottom every time the user interacts with anything.**

A slider moves → whole script reruns. A button is clicked → whole script reruns.
This sounds inefficient, but it means your app is always in sync with its inputs.
There is no manual "refresh" logic to write.

---

## Part 1: Your First App

### 1A — Hello, Streamlit

Create a new file called `app.py`:

```python
import streamlit as st

st.title("CS 108 — My First App")
st.write("This is a web app written in Python.")
```

Run it:

```bash
streamlit run app.py
```

**[OBSERVE]** What appears in the browser? Now add this line and save the file:

```python
st.write("I just added a line.")
```

**[OBSERVE]** What happened in the browser when you saved? Did you have to refresh?

&nbsp;

&nbsp;

### 1B — Text Elements

Replace your app with this:

```python
import streamlit as st

st.title("Text Elements")
st.header("This is a header")
st.subheader("This is a subheader")
st.write("This is body text. It supports **markdown** and *italics*.")
st.caption("This is a caption — small, muted text.")
st.code("print('hello from a code block')", language="python")
st.divider()
st.write("Above was a divider.")
```

**[OBSERVE]** How does `st.title` differ visually from `st.header`? What does `st.write`
do with the `**markdown**` syntax?

&nbsp;

&nbsp;

### 1C — Input Widgets

```python
import streamlit as st

st.title("Widgets")

name  = st.text_input("What is your name?")
age   = st.slider("How old are you?", min_value=1, max_value=100, value=20)
color = st.color_picker("Pick a color", "#89b4fa")
agree = st.checkbox("I agree this is cool")

st.write(f"Hello, {name}! You are {age} years old.")
st.write(f"Your color: {color}")
if agree:
    st.success("Great!")
```

**[OBSERVE]** Move the slider. What happens to the text below it? Trace through the
script mentally — what line produces that text, and when does it run?

&nbsp;

&nbsp;

**[OBSERVE]** Leave the name field empty. What does `f"Hello, !"` look like? How would
you guard against that in code?

&nbsp;

&nbsp;

---

## Part 2: Data — Exploring a Dataset

### Background

Streamlit was originally built for data scientists who wanted to share analyses without
building full web apps. Its data tools are first-class.

We will use a dataset of **world cities** — population, latitude, longitude, and country —
baked directly into the app.

### 2A — Load and Display Data

```python
import streamlit as st
import pandas as pd
import numpy as np

# Baked-in dataset: world cities
@st.cache_data
def load_cities():
    np.random.seed(42)
    cities = [
        ("Tokyo",       35.68,  139.69, 37400000, "Japan"),
        ("Delhi",       28.61,  77.23,  32900000, "India"),
        ("Shanghai",    31.23,  121.47, 28500000, "China"),
        ("São Paulo",  -23.55, -46.63,  22400000, "Brazil"),
        ("Mexico City", 19.43, -99.13,  22100000, "Mexico"),
        ("Cairo",       30.06,  31.25,  21300000, "Egypt"),
        ("Mumbai",      19.08,  72.88,  20700000, "India"),
        ("Beijing",     39.91,  116.39, 20400000, "China"),
        ("Dhaka",       23.72,  90.41,  21000000, "Bangladesh"),
        ("Osaka",       34.69,  135.50, 19100000, "Japan"),
        ("New York",    40.71,  -74.01, 18800000, "USA"),
        ("Karachi",     24.86,  67.01,  16100000, "Pakistan"),
        ("Buenos Aires",-34.61, -58.38, 15400000, "Argentina"),
        ("Istanbul",    41.01,  28.95,  15200000, "Turkey"),
        ("Kolkata",     22.57,  88.36,  15000000, "India"),
        ("Lagos",        6.52,   3.38,  14800000, "Nigeria"),
        ("Manila",      14.60,  120.98, 14400000, "Philippines"),
        ("Kinshasa",    -4.32,  15.32,  14300000, "DR Congo"),
        ("Tianjin",     39.13,  117.20, 14100000, "China"),
        ("Guangzhou",   23.13,  113.26, 13900000, "China"),
        ("Los Angeles", 34.05, -118.24, 13200000, "USA"),
        ("Moscow",      55.75,  37.62,  12500000, "Russia"),
        ("Shenzhen",    22.54,  114.06, 12700000, "China"),
        ("Lahore",      31.55,  74.34,  13100000, "Pakistan"),
        ("Bangalore",   12.97,  77.59,  12800000, "India"),
        ("Paris",       48.86,   2.35,   11000000, "France"),
        ("Jakarta",     -6.21,  106.85, 11000000, "Indonesia"),
        ("Chennai",     13.08,  80.27,  10900000, "India"),
        ("Lima",        -12.05, -77.04, 11200000, "Peru"),
        ("London",      51.51,  -0.13,   9300000, "UK"),
    ]
    df = pd.DataFrame(cities,
        columns=["City", "Lat", "Lon", "Population", "Country"])
    df["Population_M"] = df["Population"] / 1_000_000
    return df

df = load_cities()

st.title("World Cities Explorer")
st.dataframe(df[["City", "Country", "Population_M"]].rename(
    columns={"Population_M": "Population (M)"}
))
st.write(f"Showing {len(df)} cities.")
```

**[OBSERVE]** What does `@st.cache_data` do? Remove it, save, and interact with a widget.
Does the function run again? Add it back. What problem does caching solve?

&nbsp;

&nbsp;

### 2B — Filtering and Charts

```python
# add below the dataframe display:

st.subheader("Filter by Population")
min_pop = st.slider("Minimum population (millions)",
                    min_value=1.0, max_value=30.0, value=10.0, step=0.5)

filtered = df[df["Population_M"] >= min_pop].sort_values(
    "Population_M", ascending=False)

st.bar_chart(filtered.set_index("City")["Population_M"])
st.write(f"{len(filtered)} cities above {min_pop}M people.")
```

**[OBSERVE]** Move the slider slowly from left to right. What happens to the chart?
At what threshold do cities start disappearing from the chart?

&nbsp;

&nbsp;

### 2C — Map

```python
# add below the bar chart:

st.subheader("City Locations")
map_data = filtered[["Lat", "Lon"]].rename(
    columns={"Lat": "lat", "Lon": "lon"})
st.map(map_data)
```

**[OBSERVE]** Filter to only the most populous cities (slider at ~20M). Where are they
concentrated geographically? Does that match your expectation?

&nbsp;

&nbsp;

**[OBSERVE]** `st.map` requires columns named exactly `lat` and `lon`. What would happen
if you passed `"Lat"` and `"Lon"` without renaming? Try it.

&nbsp;

&nbsp;

### 2D — Sidebar

Move the slider into the sidebar to clean up the layout:

```python
# replace st.slider(...) with:
with st.sidebar:
    st.header("Filters")
    min_pop = st.slider("Minimum population (millions)",
                        min_value=1.0, max_value=30.0,
                        value=10.0, step=0.5)
```

**[OBSERVE]** Where does the slider appear now? What kind of apps benefit from putting
controls in the sidebar?

&nbsp;

&nbsp;

---

## Part 3: Building a Web App

### Background

Streamlit's layout system lets you arrange content in columns, tabs, and expandable
sections. Before building the generative art app, you need one more tool: **columns**.

### 3A — Columns and Tabs

```python
import streamlit as st

st.title("Layout Demo")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Temperature", "72°F", "+3°F")

with col2:
    st.metric("Humidity", "54%", "-2%")

with col3:
    st.metric("Wind", "8 mph", "+1 mph")

tab1, tab2 = st.tabs(["Chart", "Data"])

with tab1:
    st.write("Chart goes here.")

with tab2:
    st.write("Data goes here.")
```

**[OBSERVE]** What does `with col1:` do? How does Streamlit know which elements belong
to which column?

&nbsp;

&nbsp;

### 3B — Session State

Remember: the script reruns on every interaction. That means local variables reset.
**Session state** persists values across reruns.

```python
import streamlit as st

if "count" not in st.session_state:
    st.session_state.count = 0

st.title("Counter")
st.write(f"Count: {st.session_state.count}")

col1, col2 = st.columns(2)
with col1:
    if st.button("Increment"):
        st.session_state.count += 1
with col2:
    if st.button("Reset"):
        st.session_state.count = 0
```

**[OBSERVE]** Click increment several times. Now add a `st.slider` below the buttons.
Move the slider. Does the count reset? Why not?

&nbsp;

&nbsp;

**[REFLECT]** Without session state, what would happen to `count` every time a button
is clicked?

&nbsp;

&nbsp;

---

## Part 4: Generative Art App

### Background

Everything you built in the generative art lab — reaction-diffusion, galaxies, particle
systems — lived in a terminal script. Now you will wrap parametric art in a Streamlit
interface so anyone with a browser can use it.

The app will generate **three visual styles**: a noise field, a spiral system, and a
Lissajous figure. Each is controlled entirely by sliders.

### 4A — The Base App Structure

Create a new file called `art_app.py`:

```python
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

st.set_page_config(page_title="Generative Art", layout="wide")
st.title("🎨 Generative Art Studio")
st.caption("Every parameter change produces a new piece.")

# Sidebar controls
with st.sidebar:
    st.header("Controls")

    style = st.selectbox("Art style",
        ["Noise Field", "Spiral System", "Lissajous"])

    st.divider()
    st.subheader("Parameters")

    seed = st.slider("Seed", 0, 999, 42)
    cmap = st.selectbox("Color palette", [
        "inferno", "plasma", "viridis", "magma",
        "cool", "spring", "twilight", "cubehelix"
    ])
    resolution = st.slider("Resolution", 50, 400, 200, step=50)

    st.divider()
    generate = st.button("✨ Generate", use_container_width=True)
```

**[OBSERVE]** Run `streamlit run art_app.py`. What appears in the sidebar? What does
`st.set_page_config(layout="wide")` do to the page? Try removing it.

&nbsp;

&nbsp;

### 4B — Noise Field

Add this generator function and render block after the sidebar:

```python
def make_noise_field(seed, resolution, cmap, octaves, scale, warp):
    np.random.seed(seed)
    N = resolution

    # Layered sine noise (approximates Perlin noise)
    x = np.linspace(0, scale * np.pi, N)
    y = np.linspace(0, scale * np.pi, N)
    X, Y = np.meshgrid(x, y)

    field = np.zeros((N, N))
    for i in range(1, octaves + 1):
        freq = 2 ** i
        amp  = 1.0 / i
        offset_x = np.random.uniform(0, 100)
        offset_y = np.random.uniform(0, 100)
        field += amp * np.sin(freq * X + offset_x) * np.cos(freq * Y + offset_y)

    # Domain warping: feed field back into itself
    if warp > 0:
        field = np.sin(field * warp + X) * np.cos(field * warp + Y)

    return field

# Noise-specific sidebar controls
if style == "Noise Field":
    with st.sidebar:
        octaves = st.slider("Octaves",    1, 8, 4)
        scale   = st.slider("Scale",      1, 10, 3)
        warp    = st.slider("Warp",       0, 10, 2)

# Main render area
col_art, col_info = st.columns([3, 1])

with col_art:
    fig, ax = plt.subplots(figsize=(7, 7),
                           facecolor='#1e1e2e')
    ax.axis('off')

    if style == "Noise Field":
        field = make_noise_field(seed, resolution, cmap,
                                 octaves, scale, warp)
        ax.imshow(field, cmap=cmap, interpolation='bilinear')

    st.pyplot(fig)
    plt.close(fig)
```

**[OBSERVE]** Change the **Octaves** slider from 1 to 8. How does the level of detail in
the image change? What does each octave add?

&nbsp;

&nbsp;

**[OBSERVE]** Change **Warp** from 0 to 10 slowly. What does domain warping do to the
field? Describe the visual effect.

&nbsp;

&nbsp;

### 4C — Spiral System

Add this generator and wire it into the render block:

```python
def make_spiral(seed, n_spirals, n_points, twist, spread, cmap):
    np.random.seed(seed)
    fig, ax = plt.subplots(figsize=(7, 7), facecolor='#1e1e2e')
    ax.set_facecolor('#1e1e2e')
    ax.axis('off')

    colormap = plt.get_cmap(cmap)

    for s in range(n_spirals):
        offset = (2 * np.pi / n_spirals) * s
        t      = np.linspace(0.1, 4 * np.pi, n_points)
        r      = t * spread
        noise  = np.random.normal(0, 0.15 * r, n_points)

        x = (r + noise) * np.cos(t * twist + offset)
        y = (r + noise) * np.sin(t * twist + offset)

        colors = colormap(np.linspace(0, 1, n_points))
        ax.scatter(x, y, c=colors, s=0.8, linewidths=0, alpha=0.7)

    return fig
```

Add spiral-specific controls to the sidebar and extend the render block:

```python
# inside "if style == ..." sidebar block:
if style == "Spiral System":
    with st.sidebar:
        n_spirals = st.slider("Number of spirals", 1, 12, 4)
        n_points  = st.slider("Points per spiral", 100, 3000, 1000, step=100)
        twist     = st.slider("Twist",   1, 5, 1)
        spread    = st.slider("Spread",  1, 10, 3)

# inside col_art render block, add elif:
elif style == "Spiral System":
    fig = make_spiral(seed, n_spirals, n_points, twist, spread, cmap)
    st.pyplot(fig)
    plt.close(fig)
```

**[OBSERVE]** Set spirals to 1 and twist to 1. Now increase twist to 5. What happens to
the spiral's shape?

&nbsp;

&nbsp;

**[OBSERVE]** Increase **Points per spiral** to 3000. Does the image look better? Does
the app feel slower? What is the tradeoff?

&nbsp;

&nbsp;

### 4D — Lissajous Figures

A Lissajous figure is the path traced by a point oscillating in two perpendicular
directions at different frequencies — like a pendulum on a pendulum.

```python
def make_lissajous(seed, a, b, delta, n_points, thickness, cmap):
    np.random.seed(seed)
    t = np.linspace(0, 2 * np.pi, n_points)

    x = np.sin(a * t + delta)
    y = np.sin(b * t)

    # Color by position along path
    fig, ax = plt.subplots(figsize=(7, 7), facecolor='#1e1e2e')
    ax.set_facecolor('#1e1e2e')
    ax.axis('off')

    colormap = plt.get_cmap(cmap)
    colors   = colormap(np.linspace(0, 1, n_points))

    for i in range(n_points - 1):
        ax.plot([x[i], x[i+1]], [y[i], y[i+1]],
                color=colors[i], linewidth=thickness, alpha=0.8)

    return fig
```

Add Lissajous controls:

```python
if style == "Lissajous":
    with st.sidebar:
        a         = st.slider("Frequency A", 1, 10, 3)
        b         = st.slider("Frequency B", 1, 10, 2)
        delta     = st.slider("Phase shift", 0.0, 3.14, 1.57, step=0.01)
        n_points  = st.slider("Points", 500, 5000, 2000, step=500)
        thickness = st.slider("Line thickness", 0.5, 4.0, 1.0, step=0.5)

elif style == "Lissajous":
    fig = make_lissajous(seed, a, b, delta, n_points, thickness, cmap)
    st.pyplot(fig)
    plt.close(fig)
```

**[OBSERVE]** Set A=3, B=2. Count the loops. Now try A=5, B=4. What is the relationship
between the frequency ratio and the number of loops?

&nbsp;

&nbsp;

**[OBSERVE]** Keep A and B fixed and slowly drag the **Phase shift** slider. What happens
to the figure? At what value does it look most like a circle?

&nbsp;

&nbsp;

**[REFLECT]** All three styles — noise field, spiral, Lissajous — are produced by math
functions with no randomness except the seed. How is this different from the reaction-
diffusion and particle life simulations? What does "generative" mean in each case?

&nbsp;

&nbsp;

### 4E — Info Panel and Download

Add metadata and a download button in the info column:

```python
with col_info:
    st.subheader("About")

    if style == "Noise Field":
        st.write("Layered sine waves create organic texture. "
                 "Domain warping feeds the field back into itself.")
        st.metric("Layers", octaves)
        st.metric("Warp intensity", warp)

    elif style == "Spiral System":
        st.write("Logarithmic spirals with additive noise. "
                 "Twist controls how tightly the arm winds.")
        st.metric("Total points", n_spirals * n_points)

    elif style == "Lissajous":
        st.write("Perpendicular oscillations at different frequencies. "
                 "Integer ratios produce closed curves.")
        st.metric("Ratio A:B", f"{a}:{b}")

    st.divider()

    # Download current figure as PNG
    import io
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150,
                bbox_inches='tight', facecolor='#1e1e2e')
    buf.seek(0)
    st.download_button(
        label="⬇ Download PNG",
        data=buf,
        file_name=f"{style.lower().replace(' ','_')}_{seed}.png",
        mime="image/png",
        use_container_width=True,
    )
```

**[OBSERVE]** Click the download button. Where does the file go? Open it — does it match
what you see in the browser?

&nbsp;

&nbsp;

**[OBSERVE]** Change the seed and generate a new image, then download again. How does the
filename change? Why is that useful?

&nbsp;

&nbsp;

---

## Part 5: Deploying (Optional)

Streamlit apps can be shared publicly for free via **Streamlit Community Cloud**.

1. Push your `art_app.py` to a public GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account and select the repo
4. Click Deploy

Anyone in the world can then use your app at a public URL — no installation required.

**[OBSERVE]** What files would someone need in your GitHub repo for the app to deploy
correctly? (Hint: think about dependencies.)

&nbsp;

&nbsp;

---

## Reflection

**[REFLECT]** Every lab this quarter has produced something that runs on your machine.
Streamlit produces something that runs in a browser and can be shared with anyone. What
new kinds of projects does that make possible?

&nbsp;

&nbsp;

---

## Portfolio Submission

Tune any of the three art styles until you produce an image you find genuinely interesting.
Download it using the in-app button.

**Which style did you choose?**

&nbsp;

**Parameters** (seed, palette, style-specific values):

&nbsp;

**Artist statement** — what were you going for, and what surprised you about the controls?

&nbsp;

&nbsp;

&nbsp;

---

*CS 108 — The Art and Practice of Computer Science | Walla Walla University*