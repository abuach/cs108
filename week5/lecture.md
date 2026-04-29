---
marp: true
theme: default
paginate: true
backgroundColor: #ffffff
color: #1e1e2e
style: |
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

# Pygame
## Interactive Graphics from Scratch

CS 108 — The Art and Practice of Computer Science

---

## What Is Pygame?

A Python library that gives you three things:

- A **window** to draw into
- A **surface** (grid of pixels) to draw on
- An **event system** to respond to input

Everything else: games, simulations, generative art — you build yourself.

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

This usually trips people up — it's the opposite of math class.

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

This is the foundation. Every `pygame` program starts here.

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

## Lab Today

| Part | Concept |
|------|---------|
| 1 | Drawing primitives, coordinates, color |
| 2 | Movement, bounce, keyboard, mouse |
| 3 | Particle class, spawning, trails |
| 4 | Attractor force, color modes, gravity |

---

<!-- _class: title -->

# LAB 4!
## https://github.com/abuach/108students/tree/main/labs