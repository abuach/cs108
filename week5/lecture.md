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
---

<!-- _class: title -->

# Pygame
## Interactive Graphics from Scratch

CS 108 — The Art and Practice of Computer Science

---

## What Is Pygame?

A Python library that gives you three things:

- A **window** to draw into
- A **surface** (grid of pixels) to draw on
- An **event system** to respond to input

That's it. Everything else — games, simulations, generative art — you build yourself.

---

## The Screen Is a Grid of Pixels

An 800 × 600 window is **480,000 pixels**

Each pixel has an `(x, y)` coordinate

```
(0,0) ────────────────► x
  │
  │
  │
  ▼
  y
```

**Origin is top-left. Y increases downward.**

This trips people up — it's the opposite of math class.

---

## Colors Are Tuples

```python
(255, 0,   0  )   # red
(0,   255, 0  )   # green
(0,   0,   255)   # blue
(255, 255, 0  )   # yellow
(255, 255, 255)   # white
(0,   0,   0  )   # black
```

**R, G, B** — each value 0 to 255

Mix them like light, not paint. Red + Green = Yellow.

---

## Drawing Primitives

```python
# Circle: surface, color, center, radius
pygame.draw.circle(screen, (137, 180, 250), (400, 300), 60)

# Rectangle: surface, color, (x, y, w, h)
pygame.draw.rect(screen, (166, 227, 161), (100, 100, 120, 80))

# Line: surface, color, start, end, thickness
pygame.draw.line(screen, (243, 139, 168), (0, 0), (800, 600), 2)
```

Everything is a function call. Nothing persists unless you draw it every frame.

---

## The Game Loop

Every interactive program — game, simulation, art toy — runs the same loop:

```
while True:
    1. handle events   ← what did the user do?
    2. update state    ← move things, apply physics
    3. draw            ← paint the current state
```

**60 times per second.** That's one frame every ~16ms.

---

## The Skeleton

```python
import pygame, sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock  = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    screen.fill((30, 30, 46))      # clear
    # draw things here
    pygame.display.flip()          # push to screen
    clock.tick(60)                 # cap at 60 FPS
```

This is the foundation. Every lab program starts here.

---

## Movement = Position + Velocity

```python
x, y   = 400, 300   # position
vx, vy = 3, 2       # velocity (pixels per frame)

# each frame:
x += vx
y += vy
```

Velocity is just **how much position changes per frame**

Bouncing off a wall = **negate the velocity**:

```python
if x <= 0 or x >= WIDTH:
    vx = -vx
```

---

## Two Kinds of Input

### Events — things that *happen once*
```python
for event in pygame.event.get():
    if event.type == pygame.KEYDOWN:      # key was pressed
    if event.type == pygame.MOUSEBUTTONDOWN:  # click
```

### Polling — things that are *held right now*
```python
keys    = pygame.key.get_pressed()
buttons = pygame.mouse.get_pressed()

if keys[pygame.K_LEFT]:   x -= 4
if buttons[0]:            # left mouse held
```

Use **events** for one-shots. Use **polling** for continuous motion.

---

## Classes for Many Objects

One bouncing ball = easy with variables

One hundred bouncing particles = *use a class*

```python
class Particle:
    def __init__(self, x, y):
        self.x    = x
        self.y    = y
        self.vx   = random.uniform(-3, 3)
        self.vy   = random.uniform(-3, 3)
        self.life = 1.0

    def update(self):
        self.x    += self.vx
        self.y    += self.vy
        self.life -= 0.02

    def is_dead(self):
        return self.life <= 0
```

---

## Managing a List of Particles

```python
particles = []

# spawn on click
if event.type == pygame.MOUSEBUTTONDOWN:
    for _ in range(20):
        particles.append(Particle(mx, my))

# update all
for p in particles:
    p.update()

# remove dead ones
particles = [p for p in particles if not p.is_dead()]

# draw all
for p in particles:
    p.draw(screen)
```

The list shrinks and grows automatically. No manual bookkeeping.

---

## Trails: Don't Fully Erase

Normal: `screen.fill(color)` — **wipes everything**

Trail effect: paint a *semi-transparent* layer instead

```python
fade = pygame.Surface((WIDTH, HEIGHT))
fade.set_alpha(20)           # 0 = invisible, 255 = solid
fade.fill((30, 30, 46))
screen.blit(fade, (0, 0))    # dims old frames instead of erasing
```

Low alpha → long trails. High alpha → short trails.

This one change turns a particle system into generative art.

---

## Emergence, Again

The particle toy you'll build today has:

- ~10 lines of physics
- ~10 lines of drawing
- ~10 lines of input

The output looks like **nebulae, fire, aurora**

Nobody programmed those. They *emerged* from simple rules running fast.

Same principle as reaction-diffusion, particle life, double pendulum.

**The pattern: simple rules + time = complexity**

---

## What You're Building Today

| Part | Concept |
|------|---------|
| 1 | Drawing primitives, coordinates, color |
| 2 | Movement, bounce, keyboard, mouse |
| 3 | Particle class, spawning, trails |
| 4 | Attractor force, color modes, gravity |
| 5 | Full toy + portfolio screenshot |

---

<!-- _class: title -->

# Let's build something

*open a new file and type the skeleton from slide 7*