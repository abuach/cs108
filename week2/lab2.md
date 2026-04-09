# CS 108 Lab: Worlds Within Worlds
## Observing the Entity-Component Architecture of A-Frame

**Course:** CS 108 — The Art and Practice of Computer Science
**Time:** ~90 minutes
**Format:** In-browser, no installation required
**Pairs:** Work with a partner

---

> **What are we doing today?**
> You're going to *explore* a series of live 3D web worlds, each one built to highlight a specific idea from A-Frame's architecture. Your job is to look, poke, break things, and observe. You're not writing code from scratch — you're reading code that's already running and making sense of what it does.

---

## 🧭 Before You Start: Open the Browser Tools

Every demo in this lab is a single HTML file you can open in your browser. To see the structure of each scene:

1. Right-click anywhere on the page → **Inspect** (or press `F12`)
2. Click the **Elements** tab
3. Look for the `<a-scene>` tag — everything inside it is your 3D world

Keep this panel open the whole time. It's your X-ray vision.

---

## Part 1 — Entities and Components: The Building Blocks

### 🌍 Demo Scene 1A: The Empty Stage

Open this in your browser (paste into a new tab):

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
  <script src="https://unpkg.com/aframe-environment-component/dist/aframe-environment-component.min.js"></script>
</head>
<body>
  <a-scene>
    <a-entity environment="preset: forest; groundColor: #445; grid: cross"></a-entity>
    <a-entity id="player" position="0 1.6 3">
      <a-camera></a-camera>
    </a-entity>
  </a-scene>
</body>
</html>
```

Save this as `scene1a.html` and open it, or paste it into [glitch.com/edit](https://glitch.com/edit).

**Navigate:** WASD to move, mouse to look around.

**Observe:**
- In the Inspector (Elements tab), find the `<a-entity>` with the `environment` attribute. Click on it.
- Notice that a single attribute (`environment="preset: forest"`) produces an entire world — sky, ground, fog, trees, lighting.
- Now find the `<a-entity id="player">` and the `<a-camera>` inside it.

> 💬 **Reflect (pick one):**
> - An entity by itself doesn't *do* or *look* like anything. It becomes something through components attached to it. Given what you see here, how is this similar to how a blank document becomes a report, or a new file becomes a program?

---

### 🌊 Demo Scene 1B: Ocean World

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
  <script src="https://cdn.jsdelivr.net/gh/nicktarnold/aframe-ocean-extras@master/dist/ocean-extras.min.js"></script>
</head>
<body>
  <a-scene fog="type: exponential; color: #a0d8ef; density: 0.03">
    <a-entity ocean="width: 100; depth: 100; density: 40; speed: 1; color: #006994; opacity: 0.9"
              rotation="-90 0 0"
              position="0 0 0">
    </a-entity>
    <a-sky color="#a0d8ef"></a-sky>
    <a-entity light="type: directional; color: #fff; intensity: 1.2" position="1 1 0"></a-entity>
    <a-entity id="boat" position="0 0.5 -2">
      <a-box color="#8B4513" width="1.5" height="0.3" depth="3"></a-box>
      <a-cone color="#ffffff" radius-bottom="0.05" height="2" position="0 1.2 0"></a-cone>
    </a-entity>
    <a-entity position="0 1.6 4">
      <a-camera wasd-controls look-controls></a-camera>
    </a-entity>
  </a-scene>
</body>
</html>
```

**Observe:**
- Find `<a-scene fog="...">` in the Inspector. The `fog` attribute is a **component on the scene itself**.
- Find `<a-entity id="boat">`. It has no components other than `position` — it's a **parent entity** acting as a container. Its children (`a-box`, `a-cone`) are the visual pieces.
- Find the `ocean` entity. It uses `rotation="-90 0 0"` — why do you think a flat plane needs to be rotated?

> 💬 **Reflect:**
> - The boat is made of two shapes nested under one parent entity. When you move the parent, both shapes move together. How does this parent/child structure compare to folders on your computer or sections in a document?

---

## Part 2 — Components as Behavior: Physics

### 🎳 Demo Scene 2: Bowling Alley

This scene adds physics. Watch what happens when objects have mass and gravity applied to them.

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
  <script src="https://cdn.jsdelivr.net/gh/nicktarnold/aframe-extra@v6.1.0/dist/aframe-extras.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/aframe-physics-system@4.0.1/dist/aframe-physics-system.min.js"></script>
</head>
<body>
  <a-scene physics="gravity: -9.8; debug: true">

    <!-- The floor -->
    <a-plane static-body
             color="#c8a97e" width="20" height="20"
             rotation="-90 0 0" position="0 0 0">
    </a-plane>

    <!-- Pins -->
    <a-cylinder static-body color="white" radius="0.08" height="0.4"
                position="0 0.2 -5"></a-cylinder>
    <a-cylinder static-body color="white" radius="0.08" height="0.4"
                position="0.2 0.2 -5.4"></a-cylinder>
    <a-cylinder static-body color="white" radius="0.08" height="0.4"
                position="-0.2 0.2 -5.4"></a-cylinder>

    <!-- The ball — dynamic-body makes it fall and collide -->
    <a-sphere dynamic-body
              color="#cc0000" radius="0.15"
              position="0 3 0"
              velocity="0 0 -4">
    </a-sphere>

    <a-sky color="#1a1a2e"></a-sky>
    <a-entity light="type: point; color: #fff; intensity: 1.5" position="0 4 -2"></a-entity>
    <a-entity position="0 1.6 4"><a-camera></a-camera></a-entity>
  </a-scene>
</body>
</html>
```

**Observe:**
- When the scene loads, the ball falls and rolls toward the pins. Find the ball's `<a-sphere>` in the Inspector.
- It has **two key components** beyond position and color: `dynamic-body` and `velocity`.
- The floor and pins have `static-body` — they don't move, but they participate in collisions.
- With `physics="debug: true"` on `<a-scene>`, you'll see green wireframes showing the collision geometry.

> 💬 **Reflect:**
> - `dynamic-body` and `static-body` are components that *add behavior* to entities. Neither the ball nor the floor "knows" about physics on their own — the component plugs that capability in. What other real-world example can you think of where an object gets new abilities by being connected to something else?

---

## Part 3 — State: Making Things React to the World

### ✨ Demo Scene 3: The Magic Portal

This scene uses **aframe-state-component** to track whether a portal is open or closed, and changes the scene accordingly.

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
  <script src="https://unpkg.com/aframe-state-component/dist/aframe-state-component.min.js"></script>
  <script src="https://unpkg.com/aframe-environment-component/dist/aframe-environment-component.min.js"></script>
  <script>
    AFRAME.registerState({
      initialState: { portalOpen: false, visitCount: 0 },
      handlers: {
        openPortal: function(state) {
          state.portalOpen = true;
          state.visitCount += 1;
        },
        closePortal: function(state) {
          state.portalOpen = false;
        }
      }
    });
  </script>
</head>
<body>
  <a-scene>
    <a-entity environment="preset: starry; groundColor: #111; fog: 0.7"></a-entity>

    <!-- Portal ring -->
    <a-torus position="0 1.5 -4" radius="0.9" radius-tubular="0.05"
             color="#7b2fff"
             animation="property: rotation; to: 0 360 0; loop: true; dur: 8000; easing: linear">
    </a-torus>

    <!-- Portal interior — bind-for-bool toggles visibility based on state -->
    <a-circle bind-for-bool__visible="portalOpen: visible"
              position="0 1.5 -4" radius="0.85"
              color="#00ffff" opacity="0.7"
              visible="false">
    </a-circle>

    <!-- The button -->
    <a-box position="0 0.5 -2" color="#7b2fff" depth="0.2" width="0.6" height="0.3"
           event-set__mouseenter="color: #ff00ff"
           event-set__mouseleave="color: #7b2fff"
           cursor-listener
           id="portal-btn">
    </a-box>
    <a-text value="OPEN" position="-0.12 0.5 -1.87" color="white" scale="0.5 0.5 0.5"></a-text>

    <script>
      document.querySelector('#portal-btn').addEventListener('click', () => {
        const isOpen = AFRAME.scenes[0].systems.state.state.portalOpen;
        AFRAME.scenes[0].emit(isOpen ? 'closePortal' : 'openPortal');
      });
    </script>

    <a-entity position="0 1.6 3"><a-camera cursor="fuse: false"></a-camera></a-entity>
    <a-sky color="#0a0015"></a-sky>
  </a-scene>
</body>
</html>
```

**Observe:**
- Look at the `<script>` block that calls `AFRAME.registerState(...)`. It defines an `initialState` (what's true when the scene starts) and `handlers` (functions that change state).
- The `<a-circle>` (the portal glow) has `bind-for-bool__visible="portalOpen: visible"`. This means: *whenever `portalOpen` is true, make me visible.*
- Click the purple box — the portal opens. Click again — it closes.
- Open the Inspector and watch the `visible` attribute on the `<a-circle>` change in real time.

> 💬 **Reflect:**
> - State separates *what's true about the world* from *how things look*. The circle entity doesn't decide when to appear — it just watches the state and responds. Can you think of a real-world app (like a phone app) where the display is separate from the underlying truth about data?

---

## Part 4 — Particles: Components Can Be Pure Effects

### 🎆 Demo Scene 4: Particle Volcano

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
  <script src="https://unpkg.com/aframe-particle-system-component@1.1.x/dist/aframe-particle-system-component.min.js"></script>
  <script src="https://unpkg.com/aframe-environment-component/dist/aframe-environment-component.min.js"></script>
</head>
<body>
  <a-scene>
    <a-entity environment="preset: volcano; groundColor: #330000"></a-entity>

    <!-- Eruption: particles shoot upward from the cone tip -->
    <a-entity position="0 3.2 -6"
      particle-system="
        preset: dust;
        color: #ff4400, #ffaa00, #888;
        velocityValue: 0 4 0;
        velocitySpread: 2 1 2;
        particleCount: 800;
        size: 0.4;
        maxAge: 2;
        blending: additive">
    </a-entity>

    <!-- A second layer: ash drifting out sideways -->
    <a-entity position="0 3 -6"
      particle-system="
        preset: snow;
        color: #555, #333;
        velocityValue: 1 0.5 0;
        velocitySpread: 2 0.2 2;
        particleCount: 400;
        size: 0.2;
        maxAge: 4">
    </a-entity>

    <!-- Volcano cone -->
    <a-cone color="#331100" radius-bottom="2" radius-top="0.3"
            height="3.5" position="0 1.75 -6"></a-cone>

    <a-entity position="0 1.6 4"><a-camera></a-camera></a-entity>
  </a-scene>
</body>
</html>
```

**Observe:**
- There are **two separate particle system entities** — one for the fire/lava, one for the ash. Both are components on otherwise featureless entities.
- Find the eruption entity in the Inspector. Observe its `particle-system` component attribute. Each property is a *parameter* tuning the behavior.
- Try editing `velocityValue` live in the Inspector (double-click the attribute value). Change `0 4 0` to `0 8 0` and press Enter. Watch the eruption change instantly — no page reload.

> 💬 **Reflect:**
> - You just modified a component's parameter while the scene was live. In what ways is this similar to adjusting settings in an app or game, versus having to rebuild the whole program?

---

## Part 5 — Multiuser: Your Components, Networked

### 🌐 Demo Scene 5: The Shared Campfire

This is the most ambitious scene. It uses **networked-aframe (NAF)** so that multiple people in the same URL see each other's avatars and movements in real time.

> **Setup:** This requires a free account. Go to **[glitch.com](https://glitch.com)**, create an account, click **New Project → glitch-hello-website**, delete the contents of `index.html`, and paste the code below. Then click **Preview → Open in new tab** to get your live URL. Share that URL with your partner — you'll both appear in the same world.

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
  <script src="https://unpkg.com/aframe-environment-component/dist/aframe-environment-component.min.js"></script>
  <script src="https://unpkg.com/networked-aframe@^0.12.0/dist/networked-aframe.min.js"></script>
  <script src="https://unpkg.com/aframe-particle-system-component@1.1.x/dist/aframe-particle-system-component.min.js"></script>
</head>
<body>
  <!-- networked-aframe server-url points to a free public signaling server -->
  <a-scene networked-scene="
      serverURL: https://networked-aframe-server.glitch.me;
      app: cs108-campfire;
      room: room1;
      adapter: wseasyrtc">

    <a-assets>
      <!-- Avatar template: what other players look like to you -->
      <template id="avatar-template">
        <a-entity>
          <a-sphere color="#E8C59A" radius="0.2" position="0 0 0"></a-sphere>
          <a-cone color="#4a3728" radius-bottom="0.25" height="0.3" position="0 -0.25 0"></a-cone>
          <a-text value="Friend!" position="-0.3 0.35 0" scale="0.5 0.5 0.5" color="white"></a-text>
        </a-entity>
      </template>
    </a-assets>

    <a-entity environment="preset: forest; groundColor: #2d3a1e; fog: 0.7"></a-entity>

    <!-- Campfire -->
    <a-cylinder color="#5c3d1a" radius="0.4" height="0.15" position="0 0.075 -3"></a-cylinder>
    <a-entity position="0 0.3 -3"
      particle-system="
        preset: dust; color: #ff6600, #ffcc00, #ff2200;
        velocityValue: 0 2 0; velocitySpread: 0.5 0.3 0.5;
        particleCount: 300; size: 0.2; maxAge: 1.5; blending: additive">
    </a-entity>
    <!-- Logs -->
    <a-cylinder color="#3b2006" radius="0.07" height="0.9"
                rotation="0 0 60" position="0.2 0.07 -3"></a-cylinder>
    <a-cylinder color="#3b2006" radius="0.07" height="0.9"
                rotation="0 0 -60" position="-0.2 0.07 -3"></a-cylinder>

    <!-- Local player: networked makes YOUR position broadcast to others -->
    <a-entity id="player"
              networked="template:#avatar-template; attachTemplateToLocal: false"
              position="0 1.6 0"
              wasd-controls look-controls>
      <a-camera></a-camera>
    </a-entity>

    <a-sky color="#0d0d0d"></a-sky>
    <a-entity light="type: point; color: #ff6600; intensity: 2; distance: 8"
              position="0 1 -3"></a-entity>
  </a-scene>
</body>
</html>
```

**Observe:**
- Find `<a-entity id="player" networked="template:#avatar-template ...">` in the Inspector.
- The `networked` component is what broadcasts this entity's `position` to the signaling server. Other users receive that position and create a copy using the `avatar-template`.
- Find `<template id="avatar-template">` inside `<a-assets>`. This is the blueprint for what you look like to *other* people — not to yourself.
- Open the **Network tab** in DevTools (next to Elements). Watch the WebSocket messages firing as you move.

> 💬 **Reflect (pick one):**
> - The `networked` component adds multiplayer to an entity without changing anything else about it. The campfire, the forest, the physics — none of them had to be written "with multiplayer in mind." What are the advantages of being able to bolt on new capabilities without rewriting the existing code?
> - The `avatar-template` defines what *you* look like to other people — but you never see yourself in it. What are some real systems where your representation to others is different from your experience of yourself?

---

## Part 6 — Teleportation: Navigation as a Component

### 🌀 Demo Scene 6: The Teleporter

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
  <script src="https://unpkg.com/aframe-environment-component/dist/aframe-environment-component.min.js"></script>
  <script src="https://unpkg.com/aframe-teleport-controls/dist/aframe-teleport-controls.min.js"></script>
</head>
<body>
  <a-scene>
    <a-entity environment="preset: yosemite; groundColor: #5a7a3a"></a-entity>

    <!-- Teleportation pads: just boxes with labels -->
    <a-box id="pad-north" color="#00ffaa" width="1.5" depth="1.5" height="0.1"
           position="0 0.05 -10">
    </a-box>
    <a-text value="NORTH PEAK" position="-0.6 0.3 -10" color="white" scale="0.6 0.6 0.6"></a-text>

    <a-box id="pad-east" color="#ff6600" width="1.5" depth="1.5" height="0.1"
           position="10 0.05 0">
    </a-box>
    <a-text value="EAST RIDGE" position="9.4 0.3 0" color="white" scale="0.6 0.6 0.6"></a-text>

    <!-- The player rig: teleport-controls is the component that handles the parabolic arc + landing -->
    <a-entity id="rig" position="0 0 0">
      <a-entity id="player-camera" position="0 1.6 0"
                camera look-controls>
      </a-entity>
      <!-- Right hand: hold right mouse button to aim -->
      <a-entity teleport-controls="
                  cameraRig: #rig;
                  teleportOrigin: #player-camera;
                  button: trigger;
                  collisionEntities: #pad-north, #pad-east;
                  landingNormal: 0 1 0;
                  curveLineColor: #00ffaa;
                  curveNumberPoints: 30">
      </a-entity>
    </a-entity>

    <a-entity light="type: ambient; intensity: 0.6"></a-entity>
    <a-entity light="type: directional; intensity: 1" position="1 2 1"></a-entity>
  </a-scene>
</body>
</html>
```

> **To use teleport:** Hold down the right mouse button to see the arc. Release on a green or orange pad to land there.

**Observe:**
- Find the `teleport-controls` entity in the Inspector. Note that it has no visual geometry — it's an invisible entity whose only purpose is to run the teleport logic.
- `cameraRig: #rig` is a component *parameter* pointing to another entity by ID. The component reaches outside itself to move something else.
- `collisionEntities: #pad-north, #pad-east` tells the component which surfaces are valid landing zones. Remove `#pad-east` from the attribute live in the Inspector — try to land on the east pad.

> 💬 **Reflect:**
> - Teleportation is just a component — it can be added to or removed from any entity without changing the scene. Compare this to how accessibility features work in apps or buildings: they're often designed as "add-ons" rather than built into the core structure. Is that a good design approach? What are the tradeoffs?

---

## 🔬 Synthesis: The ECS Mental Model

Before you finish, use the Inspector one more time. Open any scene and look at any entity. Notice:

| What you see | What it means |
|---|---|
| `<a-entity>` | An entity — a blank container with an ID and a position |
| `position="0 1.6 3"` | The `position` component — gives the entity a location |
| `color="#ff0000"` | A property on a geometry/material component |
| `particle-system="..."` | A third-party component — plugged in via a `<script>` tag |
| `networked="..."` | Another component — adds a whole new capability |
| `<a-box>`, `<a-sphere>` | Shorthand entities that come pre-loaded with geometry + material components |

**The core idea:** In Entity-Component Systems (ECS), you don't build objects by writing a big `Ball` class with everything inside it. Instead, you take a blank entity and *compose* it — attaching small, focused components that each do one thing. The entity becomes whatever its components make it.

---

## ✅ Lab Submission

In your portfolio journal (Discord or course site), post **one screenshot** from any scene and write **3–5 sentences** answering:

1. Pick one component you observed today. Describe: what entity it was attached to, what it *did* to that entity, and whether you could imagine attaching it to a different kind of entity.
2. After playing in all six scenes: in your own words, what is an Entity-Component System? Don't look it up — write from what you observed.

---

## 🚀 Going Further (Optional)

Want to keep experimenting? Try these:

- **Swap `environment` presets:** Replace `forest` with `tron`, `contact`, `egypt`, `checkerboard`, `threetowers`, or `osiris`.
- **Change the physics gravity:** In Scene 2, set `gravity: 0` on `<a-scene physics>` — what happens to the ball?
- **Add particles to the campfire's logs** in Scene 5 — give them a slow smoldering effect with a different color.
- **Combine teleport + multiplayer** — merge the teleporter code into the campfire scene and see if both players see each other teleport.

---

*Lab developed for CS 108 — The Art and Practice of Computer Science, Walla Walla University*