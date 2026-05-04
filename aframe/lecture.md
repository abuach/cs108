---
marp: true
theme: default
paginate: true
backgroundColor: #f8f7f4
color: #1e1e2e
style: |
  section {
    font-family: 'Segoe UI', sans-serif;
    padding: 50px 60px;
    background-color: #f8f7f4;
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
    background: #ede9fe;
    border-radius: 6px;
    padding: 2px 6px;
  }
  pre {
    background: #ede9fe;
    border-left: 4px solid #7c3aed;
    border-radius: 8px;
    padding: 20px;
  }
  pre code {
    background: transparent;
    padding: 0;
    color: #1e1e2e;
    font-size: 0.82em;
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
    background: #f8f7f4;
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
    background: #ede9fe;
    border-radius: 10px;
    padding: 20px;
  }
  .callout {
    background: #fef9f0;
    border-left: 4px solid #f43f5e;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
  }
  .success {
    background: #f0fdf4;
    border-left: 4px solid #16a34a;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
  }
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
    background: #ede9fe;
    color: #1e1e2e;
    padding: 9px 16px;
    border-bottom: 1px solid #ddd6fe;
  }
  tr:last-child td { border-bottom: none; }
  tr:nth-child(even) td { background: #e0d9fb; }
  blockquote {
    background: #fef9f0;
    border-left: 4px solid #f43f5e;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
    color: #1e1e2e;
  }
  blockquote p { margin: 0; }
---

<!-- _class: lead -->

# Unit 7: Worlds in a Browser

**CS 108 — The Art and Practice of Computer Science**
Walla Walla University

---

<!-- _class: divider -->

# Part 1: What is A-Frame?

Building 3D worlds with HTML

---

<!-- _class: question -->

# 🤔 You already know HTML builds web pages.

A webpage is just text, images, and links arranged on a flat screen.

**What would it take to build a 3D world in a browser — without installing anything?**

---

# A-Frame: 3D in HTML

**A-Frame** is a library that lets you describe a 3D scene the same way you describe a webpage — with tags.

```html
<a-scene>
  <a-box color="red" position="0 1 -3"></a-box>
  <a-sphere color="blue" position="1 1 -4"></a-sphere>
  <a-sky color="#88ccff"></a-sky>
</a-scene>
```

That's it. A red box, a blue sphere, a light blue sky. No game engine. No install. Just a browser tab.

> A-Frame runs on top of **Three.js** and **WebGL** — but you never have to touch those directly. A-Frame hides all that complexity behind simple HTML attributes.

---

# Why This Matters

| Approach | What you need |
|---|---|
| Unity / Unreal | Download, install, learn editor |
| OpenGL / Three.js | Hundreds of lines of setup code |
| **A-Frame** | **One `<script>` tag + HTML** |

A-Frame works in any browser. It works on phones. It works in VR headsets. And it runs instantly — your scene is a URL you can share.

---

<!-- _class: divider -->

# Part 2: Entities and Components

The core idea behind A-Frame's architecture

---

<!-- _class: question -->

# 🤔 In HTML, a `<div>` by itself is invisible and does nothing.

It becomes something useful when you add attributes: `class`, `id`, `style`, event listeners.

**What if 3D objects worked the same way — blank containers that become things through what you attach to them?**

---

# Entities: Blank Containers

In A-Frame, every object in the scene is an **entity** — written as `<a-entity>`.

By itself, an entity has no shape, no color, no behavior. It's a blank point in space.

```html
<a-entity></a-entity>  <!-- does nothing -->
```

An entity becomes something useful when you attach **components** to it.

```html
<a-entity geometry="primitive: box"
          material="color: red"
          position="0 1 -3">
</a-entity>
```

---

# Components: Capabilities You Attach

A **component** is an attribute that adds one specific capability to an entity.

| Component | What it adds |
|---|---|
| `position="0 1 -3"` | A location in 3D space |
| `geometry="primitive: box"` | A visible shape |
| `material="color: red"` | A surface appearance |
| `light="type: point"` | A light source |
| `sound="src: boom.mp3"` | An audio emitter |
| `physics="..."` | Gravity and collisions |

Each component does **one thing**. You mix and match to build what you need.

---

# Shorthand Entities

Typing `geometry` + `material` every time is verbose. A-Frame provides shortcuts:

```html
<a-box color="red" position="0 1 -3"></a-box>
<a-sphere color="blue" radius="0.5"></a-sphere>
<a-cylinder color="green" height="2"></a-cylinder>
<a-plane color="#ccc" rotation="-90 0 0"></a-plane>
<a-sky color="#88ccff"></a-sky>
```

These are just `<a-entity>` tags with common components pre-loaded. Under the hood, `<a-box>` is identical to an entity with `geometry="primitive: box"` attached.

---

# The ECS Pattern

This design — **Entity-Component System (ECS)** — is how most modern game engines work internally.

The idea:
- **Entity** = a blank object with an ID
- **Component** = a small, reusable piece of behavior
- **System** = code that runs logic on all entities that have a certain component

> You don't write a `Ball` class with physics, rendering, and sound all mixed together. You take a blank entity and attach a physics component, a rendering component, and a sound component separately.

This makes it easy to add new capabilities without breaking existing ones.

---

<!-- _class: divider -->

# Part 3: The Scene and the Camera

How A-Frame knows what you see

---

# The Scene

`<a-scene>` is the outermost container. Everything inside it is part of your 3D world.

```html
<a-scene>
  <!-- all your entities go here -->
</a-scene>
```

The scene itself can have components too:

```html
<a-scene fog="type: exponential; color: #aaa; density: 0.05"
         physics="gravity: -9.8">
```

`fog` is a component on the scene. `physics` is a component on the scene. The entire world gets fog and gravity.

---

# The Camera

By default, A-Frame adds a camera for you. But you can control it explicitly:

```html
<a-entity id="player" position="0 1.6 3">
  <a-camera wasd-controls look-controls></a-camera>
</a-entity>
```

- `position="0 1.6 3"` — eye height is 1.6m, standing 3m back
- `wasd-controls` — W/A/S/D keys move you
- `look-controls` — mouse rotation

The camera is just an entity with a camera component. It works like everything else.

---

# Parent-Child Relationships

Entities can be nested. A child entity inherits its parent's position.

```html
<a-entity id="boat" position="0 0.5 -2">
  <a-box color="#8B4513" width="1.5" height="0.3" depth="3"></a-box>
  <a-cone color="white" height="2" position="0 1.2 0"></a-cone>
</a-entity>
```

Move the `boat` entity — both the hull and the mast move together.

> This is like folders on your computer. Move the folder, everything inside moves with it.

---

<!-- _class: divider -->

# Part 4: Components as Behavior

Physics, particles, and state

---

<!-- _class: question -->

# 🤔 A ball sitting on a table doesn't "know" about gravity.

Gravity acts on it from outside. If you remove gravity, the ball floats.

**What if you could add or remove physics from a 3D object the same way?**

---

# Physics as a Component

The `aframe-physics-system` library adds two components: `dynamic-body` and `static-body`.

```html
<!-- This ball falls and bounces -->
<a-sphere dynamic-body
          color="red" radius="0.15"
          position="0 3 0"
          velocity="0 0 -4">
</a-sphere>

<!-- This floor doesn't move, but stops things -->
<a-plane static-body
         rotation="-90 0 0" color="#ccc">
</a-plane>
```

Neither object "has physics built in." The component **plugs in** that capability.

---

# Particles as a Component

The `aframe-particle-system-component` library makes any entity emit particles.

```html
<a-entity position="0 3 -5"
  particle-system="
    color: #ff4400, #ffaa00;
    velocityValue: 0 4 0;
    particleCount: 800;
    size: 0.4;
    maxAge: 2">
</a-entity>
```

The entity has no geometry of its own — it just emits particles. That's it. One component, pure visual effect.

> You can stack two particle system entities for complex effects: one for fire, one for ash drifting sideways.

---

# State: Separating Truth from Appearance

Sometimes you need to track whether something *is* true, separately from how it *looks*.

```js
AFRAME.registerState({
  initialState: { portalOpen: false },
  handlers: {
    openPortal: function(state) { state.portalOpen = true; },
    closePortal: function(state) { state.portalOpen = false; }
  }
});
```

Then bind an entity's visibility to that state:

```html
<a-circle bind-for-bool__visible="portalOpen: visible"
          visible="false">
</a-circle>
```

The circle doesn't decide when to appear. It just watches the state.

---

# Why Separate State from Appearance?

Think about your phone's dark mode toggle.

- The toggle doesn't change every app — it changes **one variable** (`darkMode: true`)
- Every app that cares *watches* that variable and responds

The same principle here: one source of truth, many things responding to it.

> This is the foundation of how modern UIs are built — React, Vue, SwiftUI — they all work this way.

---

<!-- _class: divider -->

# Part 5: Third-Party Components

The ecosystem

---

<!-- _class: question -->

# 🤔 You need your scene to have an ocean. Or a forest. Or particle effects.

Writing all that from scratch would take weeks.

**What if someone already built it as a component you could just drop in with a `<script>` tag?**

---

# The A-Frame Ecosystem

A-Frame has a large library of third-party components. You load them with a `<script>` tag, then use them like any built-in component.

```html
<script src="https://unpkg.com/aframe-environment-component/..."></script>
```

```html
<a-entity environment="preset: forest; groundColor: #445; grid: cross">
</a-entity>
```

One tag. An entire world: sky, fog, trees, ground, lighting. All from one component attribute.

---

# Available Environment Presets

The `environment` component ships with many presets:

| Preset | World |
|---|---|
| `forest` | Trees, grass, fog |
| `starry` | Night sky, dark ground |
| `volcano` | Red sky, lava landscape |
| `tron` | Neon grid |
| `yosemite` | Rocky mountains |
| `egypt` | Desert, pyramids |

Swap `preset: forest` for `preset: tron` and your entire world changes — same code, different atmosphere.

---

# Components Can Reference Other Entities

Components aren't isolated. They can point at other entities by ID.

```html
<a-entity id="rig" position="0 0 0">
  <a-entity id="camera" position="0 1.6 0" camera></a-entity>
  <a-entity teleport-controls="
    cameraRig: #rig;
    teleportOrigin: #camera;
    collisionEntities: #pad-north, #pad-east">
  </a-entity>
</a-entity>
```

`teleport-controls` reaches outside itself — it references `#rig` to move the whole player when you land.

> An invisible entity running logic that moves something else. No geometry, no material — pure behavior.

---

<!-- _class: divider -->

# Part 6: Multiplayer

Your components, networked

---

<!-- _class: question -->

# 🤔 Two people open the same URL. They're in the same scene.

But by default, they each see their own private version — the server doesn't know about either of them.

**What would you need to add to make them actually see each other?**

---

# Networked A-Frame

The `networked-aframe` library adds one component: `networked`. Attach it to your player entity, and your position gets broadcast to everyone else in the room.

```html
<a-entity id="player"
          networked="template:#avatar-template; attachTemplateToLocal: false"
          position="0 1.6 0"
          wasd-controls look-controls>
  <a-camera></a-camera>
</a-entity>
```

That's the only change to the player code. Everything else — the forest, the campfire, the lights — didn't need to be rewritten.

---

# Avatar Templates

Other players see you through a **template**: a blueprint defined in `<a-assets>`.

```html
<a-assets>
  <template id="avatar-template">
    <a-entity>
      <a-sphere color="#E8C59A" radius="0.2"></a-sphere>
      <a-cone color="#4a3728" position="0 -0.25 0"></a-cone>
      <a-text value="Friend!" position="-0.3 0.35 0"></a-text>
    </a-entity>
  </template>
</a-assets>
```

- You never see this template in your own view
- When someone else enters, their client creates one copy of the template and drives it with the position data from the server

---

# How Networked A-Frame Works

```
You move  →  networked component  →  signaling server
                                          ↓
Other user  ←  receives position  ←  signaling server
Other user creates your avatar, moves it to match
```

The signaling server is just a relay. It passes position data between browsers — it doesn't run your game.

> This is how many multiplayer games work at a high level. The clever part is that the `networked` component adds multiplayer to *any* entity — the campfire, the forest, and the physics didn't have to be written "with multiplayer in mind."

---

<!-- _class: divider -->

# Part 7: The Mental Model

Putting it all together

---

# What You've Seen Today

Every demo in today's lab uses the same underlying pattern:

| What you see | What it is |
|---|---|
| `<a-entity>` | A blank container |
| `position="0 1 -3"` | The position component |
| `color="#ff0000"` | A property on the material component |
| `particle-system="..."` | A third-party component |
| `networked="..."` | Another component — adds multiplayer |
| `<a-box>`, `<a-sphere>` | Shorthand for entity + common components |

Everything is an entity. Everything interesting is a component.

---

# ECS vs. What You Might Expect

You might expect 3D objects to work like classes:

```
// The "old" way of thinking
class Ball {
    shape: Sphere
    color: Red
    physics: enabled
    sound: "bounce.mp3"
}
```

ECS flips this around:

```
entity (blank)
  + geometry component  → gets a shape
  + material component  → gets a color
  + dynamic-body        → gets physics
  + sound component     → gets audio
```

The entity *becomes* a ball through composition. It's not a ball to begin with.

---

# Why ECS?

| Old way (big classes) | ECS (components) |
|---|---|
| Hard to share behavior | Components are reusable |
| Changing one thing risks breaking others | Components are isolated |
| Adding multiplayer = rewrite everything | Just add `networked` |
| Adding teleport = rewrite player class | Just add `teleport-controls` |

> The real power: you can add capabilities to any entity without touching the entities that don't need them.

---

# The Inspector: Your X-Ray Vision

In any A-Frame scene, press `Ctrl+Alt+I` to open the **A-Frame Inspector** — a live editor for your scene.

You can:
- Click any entity and see all its components
- Edit component values in real time
- Watch attributes change as events fire

> Use it today in lab. It's the best way to build intuition for how entities and components relate.

---

# Lab Today: Worlds Within Worlds 🌍

You'll explore six live demo scenes, each highlighting a different A-Frame idea:

1. **Scene 1** — Entities and components (forest + ocean)
2. **Scene 2** — Physics (bowling alley)
3. **Scene 3** — State (magic portal)
4. **Scene 4** — Particles (volcano)
5. **Scene 5** — Multiplayer (shared campfire)
6. **Scene 6** — Teleportation (component as navigation)

You're not writing from scratch — you're reading running code and observing what it does.

---

# Lab Today: What to Submit

In your portfolio journal, post **one screenshot** from any scene and write 3–5 sentences answering:

1. Pick one component you observed. What entity was it attached to? What did it *do* to that entity?
2. In your own words: what is an Entity-Component System?

Don't look it up — write from what you observed.

---

# Lab Time! 🌋 Have fun! 😁