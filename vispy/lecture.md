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

# Week 6: Into the Third Dimension
## CS 108 — The Art and Practice of Computer Science
### Walla Walla University

---

# Where we've been

Last week you made things move in **2D** with Pygame.

Pixels on a flat screen. x goes right. y goes down.

<br>

<div class="big">→ Today we add one more direction.</div>

---

# What is 3D graphics?

The screen is still flat. So how does 3D work?

<br>

> **The trick:** we do the math of a 3D world, then *project* it onto your 2D screen — the same way your eye turns the real world into a flat image on your retina.

<br>

Your program works in (x, y, z). The library handles the flattening.

---

# Meet Vispy

**Vispy** is a Python library for real-time 3D graphics.

> Vispy is a Python library for real-time 2D/3D visualization that uses OpenGL to accelerate rendering on the GPU when available. It can also fall back to software rendering if needed.

<br>

```bash
uv add vispy pyopengl pyqt6
```

<br>

---

# The two things you always need

Every Vispy scene has exactly two pieces:

<div class="two-col">
<div class="box">

**Canvas**
The window. Like a Pygame `surface`, but 3D-aware.

```python
canvas = scene.SceneCanvas(
  bgcolor='#050510',
  size=(900, 600),
  show=True
)
```

</div>
<div class="box">

**Camera**
Your viewpoint into the scene. Controls how you look around.

```python
view = canvas.central_widget.add_view()
view.camera = scene.TurntableCamera(
  fov=50, distance=5
)
```

</div>
</div>

---

# The camera

`TurntableCamera` gives you a free camera with zero extra code.

<br>

| Action | Result |
|---|---|
| Click + drag | Rotate around the scene |
| Scroll wheel | Zoom in / out |
| Right-click drag | Pan |

<br>

It just works!

---

# Points are everything

Vispy can draw many things. We'll use one visual almost exclusively:

```python
scene.visuals.Markers(
    pos=points,       # array of (x, y, z) positions
    size=3,           # dot size in pixels
    face_color=colors # array of (R, G, B, A) colors
)
```

<br>

<div class="box-pink">

**Key idea:** if you put enough small points in the right places, you can draw *anything* — surfaces, clouds, ribbons, galaxies.

</div>

---

# Colors in Vispy

Each color is four numbers between 0 and 1:

```
(Red,  Green,  Blue,  Alpha)
 0–1    0–1    0–1    0–1
```

`Alpha` = how see-through the point is. `0` = invisible. `1` = solid.

<br>

```python
import numpy as np
colors = np.zeros((N, 4))
colors[:, 0] = 1.0   # all red
colors[:, 3] = 0.8   # slightly transparent
```

---

# NumPy: your math assistant

You don't need to loop over thousands of points. **NumPy** does it all at once.

<div class="two-col">
<div>

**Without NumPy** 😰
```python
for i in range(10000):
    x[i] = x[i] + 0.1
```

</div>
<div>

**With NumPy** 😎
```python
x += 0.1  # all 10,000 at once
```

</div>
</div>

<br>

NumPy operations work on *entire arrays* — fast, and much less typing.

---

# Animation: the timer

To animate, you change the data every frame. Vispy uses a **Timer**:

```python
def on_timer(event):
    # update your scene here
    canvas.update()   # tell vispy to redraw

app.Timer(interval=1/60, connect=on_timer, start=True)
```

<br>

`interval=1/60` means "call this function 60 times per second."

Same idea as Pygame's game loop — just cleaner.

---

# The core pattern

Every model in this lab follows the same structure:

<br>

```
1. Generate positions with NumPy math
2. Compute colors from those positions (or other data)
3. Pass to Markers visual
4. In the timer: update → redraw
```

<br>

Once you see the pattern, all five models are variations on the same idea.

---

# What you're really learning

<div class="two-col">
<div>

**On the surface:**
- How to use Vispy
- How to make 3D scenes
- How to animate with timers

</div>
<div class="box-pink">

**Underneath:**
- Arrays as geometry
- Color as information
- Math as artistic material
- Emergence from simple rules

</div>
</div>

---

# A note on complexity

None of the scenes in this lab require you to understand matrix math, OpenGL, or shaders.

<br>

<div class="box">

**The library handles the hard parts.** Your job is to understand *what* to put where — the creative and conceptual work. That's what an artist-programmer does.

</div>

---

<!-- _class: title -->

# Lab time!
## https://github.com/abuach/108students/tree/main/labs

---

*CS 108 — The Art and Practice of Computer Science*
*Walla Walla University*