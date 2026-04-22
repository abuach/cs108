---
marp: true
theme: default
paginate: true
backgroundColor: #1e1e2e
color: #cdd6f4
style: |
  section {
    font-family: 'Segoe UI', sans-serif;
    padding: 50px 60px;
  }
  h1 {
    color: #cba6f7;
    font-size: 2em;
    border-bottom: 3px solid #cba6f7;
    padding-bottom: 10px;
  }
  h2 {
    color: #89b4fa;
    font-size: 1.5em;
  }
  code {
    background: #313244;
    border-radius: 6px;
    padding: 2px 6px;
  }
  pre {
    background: #313244;
    border-left: 4px solid #cba6f7;
    border-radius: 8px;
    padding: 20px;
  }
  pre code {
    background: transparent;
    padding: 0;
    color: #cdd6f4;
    font-size: 0.85em;
  }
  .highlight {
    color: #a6e3a1;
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
    color: #89b4fa;
  }
  section.question h1 {
    font-size: 1.6em;
    text-align: center;
    border: none;
    color: #f9e2af;
  }
  section.question {
    background: #1e1e2e;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
  }
  section.question p {
    font-size: 1.15em;
    color: #89b4fa;
    max-width: 75%;
  }
  section.divider h1 {
    font-size: 2.4em;
    text-align: center;
    border: none;
    color: #cba6f7;
  }
  section.divider {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
  }
  section.divider p {
    color: #89b4fa;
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
    background: #313244;
    border-radius: 10px;
    padding: 20px;
  }
  .callout {
    background: #45475a;
    border-left: 4px solid #f38ba8;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
  }
  .success {
    background: #45475a;
    border-left: 4px solid #a6e3a1;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
  }
  .hljs-string, .hljs-doctag { color: #86efac; }
  .hljs-number, .hljs-literal { color: #fbbf24; }
  .hljs-keyword, .hljs-built_in { color: #c084fc; }
  .hljs-comment { color: #64748b; font-style: italic; }
  .hljs-title, .hljs-attr { color: #38bdf8; }
  table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
  }
  th {
    background: #cba6f7;
    color: #1e1e2e;
    font-weight: bold;
    padding: 10px 16px;
    text-align: left;
  }
  td {
    background: #313244;
    color: #cdd6f4;
    padding: 9px 16px;
    border-bottom: 1px solid #45475a;
  }
  tr:last-child td { border-bottom: none; }
  tr:nth-child(even) td { background: #3b3d52; }
  blockquote {
    background: #45475a;
    border-left: 4px solid #f38ba8;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
    color: #cdd6f4;
  }
  blockquote p { margin: 0; }
---

<!-- _class: lead -->

# CS 108 — Generative Art & Emergent Systems

---

# What Is Generative Art?

You write rules. The computer makes the art.

>A system running forward in time, producing patterns that **nobody explicitly programmed**. 

This is called *emergence*: complex behavior arising from simple rules.

---

> Today we look at four systems. Each one is a tiny algorithm that produces visuals no human would ever draw by hand.

---

# Reaction-Diffusion

## The Biology Angle

Alan Turing proposed in 1952 that animal coat patterns (leopard spots, zebra stripes) emerge from **two chemicals reacting and diffusing** across skin cells. 

>He was right. The equations are now called reaction-diffusion systems.


---

# The Idea

You have two chemicals, **U** and **V**, on a grid. At every time step:
- Both chemicals *diffuse* (spread to neighbors like ink in water)
- They *react* (V consumes U, and is itself consumed by a "kill" rate)

$$\Delta U = D_u \nabla^2 U - UV^2 + F(1-U)$$
$$\Delta V = D_v \nabla^2 V + UV^2 - (F+k)V$$

---

# The Idea

The parameters **F** (feed rate) and **k** (kill rate) are tuning knobs. Change them and you get entirely different patterns: spots, stripes, coral, labyrinths.

---

# Parameter Zoo

| F     | k     | Pattern          |
|-------|-------|------------------|
| 0.060 | 0.062 | Coral / worms    |
| 0.035 | 0.065 | Leopard spots    |
| 0.012 | 0.050 | Traveling waves  |
| 0.025 | 0.055 | Brain-like folds |

#### Mouse Interaction

We can inject chemical V wherever the mouse is dragged: painting biology in real time.
This is done via `matplotlib`'s `mpl_connect` event system.

---

# Particle Life

## The Idea

Imagine N colored particles, each attracted or repelled by particles of other colors —
but the attraction matrix is *asymmetric*. Red might love blue, but blue is repulsed by red.

That's it. From this you get flocking, predator-prey dynamics, and alien ecosystems.

---

# The Physics (simplified)

For each pair of particles, **compute a force based on distance and a user-defined attraction table**. 

```python
# Attraction matrix: rows = actor, cols = target
# Value in [-1, 1]: positive = attract, negative = repel
attraction = np.random.uniform(-1, 1, (NUM_COLORS, NUM_COLORS))
```

The emergent behavior entirely depends on the random matrix: each run is a different universe of forces.

---

# Double Pendulum Chaos

## Deterministic but Unpredictable

The double pendulum is the canonical example of *deterministic chaos*. Given exact initial conditions, it follows Newton's laws perfectly. But change the starting angle by **0.0001 degrees** and the trajectory diverges completely after ~10 seconds.

>We exploit this: launch dozens of pendulums with nearly identical starting angles and plot their trails. The divergence itself becomes the art.

---

# Generative Galaxy

## Spiral Structure from Gravity?


Our simulation is artistic, not physically accurate: we place stars on perturbed logarithmic spirals and let them drift, producing the *feel* of a galaxy.

---

# The Recipe

1. Choose N arms, distribute stars along logarithmic spirals
2. Add noise to positions and velocities
3. Draw with alpha blending — dense regions become bright cores
4. Add a central glow and dust lane tinting

```python
theta = np.linspace(0, 4 * np.pi, stars_per_arm)
r = a * np.exp(b * theta)  # logarithmic spiral
x = r * np.cos(theta + arm_offset) + noise
y = r * np.sin(theta + arm_offset) + noise
```

The result looks like a galaxy even though no gravitational simulation is happening.

---

# Connecting Themes

All four models share a deep structure:

| System | Rule | Emergence |
|---|---|---|
| Reaction-Diffusion | Local chemistry | Animal patterns |
| Particle Life | Pairwise forces | Ecosystems, flocking |
| Double Pendulum | Newtonian physics | Fractal chaos trails |
| Galaxy | Spiral geometry + noise | Cosmic structure |

In each case, **we do not draw the output**. We define a process and press play.

This is what separates generative art from digital painting: the artist designs the *system*, not the *image*.

---

### Lab! https://github.com/abuach/108students/blob/main/labs/lab2.md