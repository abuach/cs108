# CS 108 — Week 1 Lecture: Make Things Move
### Monday, March 30, 2026 | 1:00–1:50 PM

---

## Learning Objectives

By the end of this lecture, students will be able to:
- Explain the purpose and structure of a game loop
- Describe how Pygame manages sprites, events, and the display surface
- Articulate what a CS portfolio is and why it matters for career preparation
- Identify what makes an open-source project worth contributing to

---

## Part 1: Why This Class Exists (10 min)

### The gap nobody talks about

You will graduate knowing how to write code. But most employers will ask to see code you have already written — before the interview, before the offer, before the first day.

This is the portfolio problem. A transcript tells employers what courses you took. A portfolio tells them what you can actually build.

**The good news:** every project in this class is designed to be something you would want to show someone. We will use tools that professionals use, build things that actually run, and — for students who want to — contribute to real open-source projects that millions of people use.

### What a portfolio is (and is not)

A portfolio is not a list of class projects. It is a curated collection of evidence that you can:
1. Identify a problem worth solving
2. Choose appropriate tools and technologies
3. Build something that works
4. Explain what you built and why

GitHub is the de facto home for developer portfolios. By the end of this quarter, you will have a GitHub profile with real commits, real projects, and — ideally — at least one contribution to a project you did not create.

### The AI subtext

This class is also quietly about AI — not as a topic to study, but as a tool you will use constantly. Every lab will involve AI-assisted coding in some form: asking an LLM to explain an error, generate a scaffold, or review your code. We will be intentional and critical about this. The goal is not to have AI write your code — it is to understand what AI can and cannot do as a collaborator.

---

## Part 2: The Pygame Game Loop (20 min)

### What is Pygame?

Pygame is a Python library for writing video games. It has been open-source since 2000, is built on SDL (Simple DirectMedia Layer), and is used in everything from student projects to published indie games. Its GitHub repository has thousands of contributors and is actively maintained.

It is also a perfect first tool for this class because:
- You see results immediately
- The code structure introduces ideas you will use everywhere: event loops, state management, rendering
- It is genuinely fun

### The anatomy of a Pygame program

Every Pygame program has the same skeleton:

```python
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
running = True

while running:
    # 1. Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Update state
    # (move things, check collisions, update scores)

    # 3. Draw everything
    screen.fill((0, 0, 0))
    # (draw sprites, text, shapes)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

This structure — **handle events → update state → draw** — is called the **game loop**. It runs 60 times per second. Every frame, the screen is wiped and redrawn from scratch.

This pattern is not unique to games. Web servers, GUI applications, and real-time dashboards all use variations of it. Learning it here gives you a mental model you will use for the rest of your career.

### Events

Pygame gives you a queue of everything that happened since the last frame: keypresses, mouse clicks, window resizes, joystick input, and more. You iterate over that queue and decide what to do with each event.

```python
for event in pygame.event.get():
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_LEFT:
            player.move_left()
        elif event.key == pygame.K_RIGHT:
            player.move_right()
```

Events are how user intent becomes game state. Nothing moves until an event says it should.

### Sprites

A sprite is a game object — a player, an enemy, a bullet, a coin. In Pygame, the `Sprite` class gives you a standard interface: every sprite has a `rect` (its position and size) and an `image` (what it looks like).

```python
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill((0, 128, 255))
        self.rect = self.image.get_rect(center=(400, 500))

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
        if keys[pygame.K_RIGHT]:
            self.rect.x += 5
```

Sprites live in `Group` objects. Groups make it easy to update and draw everything at once:

```python
all_sprites = pygame.sprite.Group()
player = Player()
all_sprites.add(player)

# In the game loop:
all_sprites.update()
all_sprites.draw(screen)
```

### The display surface

`screen` is a `Surface` — a rectangular grid of pixels. `pygame.display.flip()` pushes whatever is on the screen surface to the monitor.

The key insight: **you are not animating objects. You are redrawing the entire scene from scratch, 60 times per second.** The illusion of motion comes from drawing things in slightly different positions each frame.

---

## Part 3: What Makes a Good Open-Source Project (10 min)

### The OSS landscape

Open-source software is software whose source code is publicly available and can be freely modified and distributed. Nearly every tool we will use in this class is open source. Python itself is open source.

Contributing to open source is one of the most powerful things you can do for your portfolio because:
- The contribution is permanent and public
- It demonstrates you can work in a real codebase, not just your own
- It shows you can communicate with maintainers professionally
- Some contributors get hired directly by projects they contributed to

### What to look for in a project

Not all OSS projects are equally welcoming to newcomers. Signs of a healthy project:
- A `CONTRIBUTING.md` file with clear instructions
- Issues labeled `good first issue` or `help wanted`
- Recent commit activity
- Maintainers who respond to issues and PRs
- A code of conduct

Pygame has all of these. So do most tools we use this quarter.

### What counts as a contribution

A contribution is not always code. OSS projects also need:
- Bug reports with clear reproduction steps
- Documentation improvements
- Test coverage for untested functions
- Translations
- Tutorials and examples

For this class, any of these count.

---

## Part 4: Setting Up and Looking Ahead (10 min)

### Installation

```bash
pip install pygame
python -m pygame.examples.aliens   # verify it works
```

If that launches a small space shooter, you are ready.

### This week's labs

**Wednesday:** Build a minimal arcade game from scratch — a moving player, a spawning obstacle, and a score. The point is not to make a great game. The point is to understand the loop by building it with your hands.

**Friday:** Read the Pygame source code on GitHub. Find the issue tracker, read open issues, and identify one you could imagine working on. Reading other people's code is a skill — we start practicing it this week.

### The project

Your final project is a piece of software you built — something you are proud to show someone. It can use any tool from this course. Start thinking now: **what problem would you actually want to solve?**

---

## Key Terms

| Term | Definition |
|------|-----------|
| Game loop | The central handle-update-draw cycle that runs every frame |
| Sprite | A game object with a position (`rect`) and appearance (`image`) |
| Surface | A rectangular grid of pixels; the canvas Pygame draws onto |
| Event queue | Input events (keys, clicks) accumulated since the last frame |
| `clock.tick(60)` | Caps frame rate at 60 FPS; keeps game speed consistent |
| Open-source software | Software with publicly available, freely modifiable source code |
| Portfolio | A curated public record of software you have built |

---

## Discussion Questions

1. The game loop redraws the entire screen every frame. Why is this simpler than tracking only which parts changed?
2. You could write a Pygame game without the `Sprite` class — just track positions as plain variables. What does the `Sprite` abstraction buy you?
3. What is a piece of software you use regularly that you would want to improve? Could that improvement be an open-source contribution?

---

*Next: Wednesday lab — build a minimal arcade game from scratch.*
