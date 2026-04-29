"""
particle_sim.py — Million-particle gravity + attraction/repulsion simulator
Target: Apple Silicon Mac (float32 SIMD, unified memory)
Stack: Arcade + NumPy (no Python loops in hot path)

Design philosophy:
  - Structure-of-Arrays (SoA): contiguous float32 arrays per field.
    Cache-friendly: NumPy reads x[0..N] in one cache line sweep,
    vs Array-of-Structs which strides across memory per particle.
  - All physics is vectorized NumPy — O(N) per step.
  - Force matrix between K types: O(K²) precomputed, O(N) applied.
  - Motion blur via transparent overlay rectangle — O(1) GPU op.
"""

import arcade
import numpy as np
import arcade.gl as gl

# GLParticleRenderer must be imported after arcade is available.
# It is instantiated inside ParticleWindow.__init__ (not at module level)
# because the OpenGL context only exists once the window is created.
try:
    from particle_gl import GLParticleRenderer
    _GL_AVAILABLE = True
except ImportError:
    _GL_AVAILABLE = False

# ── Configuration ────────────────────────────────────────────────────────────

NUM_PARTICLES   = 10000   # Scale up to ~1M on M2/M3 Pro
NUM_TYPES       = 5         # Number of species
WIDTH, HEIGHT   = 1280, 720
TARGET_FPS      = 60

# Physics constants
DT              = 0.016     # ~1/60 s timestep
FRICTION        = 0.98      # velocity damping per frame
MAX_SPEED       = 300.0     # px/s clamp
GRAVITY         = 60.0      # downward pull (px/s²)
FORCE_RADIUS    = 80.0      # attraction/repulsion cutoff (px)
FORCE_STRENGTH  = 120.0     # scale factor for inter-type forces

# Visual
POINT_SIZE      = 1.5
BLUR_ALPHA      = 40        # 0=no blur, 255=no trails. Sweet spot: 30–60
BLOOM_PASSES    = 0         # future extension

# Species colors (RGBA tuples, dark-palette glows)
TYPE_COLORS = [
    (255,  80,  80, 220),   # red
    ( 80, 200, 255, 220),   # cyan
    (140, 255, 100, 220),   # lime
    (255, 200,  50, 220),   # gold
    (200,  80, 255, 220),   # violet
]

# ── Force Matrix ──────────────────────────────────────────────────────────────
# F[i,j] ∈ [-1, 1]: how strongly type-i is attracted to type-j.
# Negative = repulsion. Set once at startup. O(K²) space.

rng = np.random.default_rng(42)
FORCE_MATRIX = (rng.random((NUM_TYPES, NUM_TYPES)) * 2 - 1).astype(np.float32)


# ── Particle State (Structure-of-Arrays) ─────────────────────────────────────

class ParticleState:
    """
    SoA layout: each field is a contiguous float32 array of length N.
    Benefit: NumPy ufuncs operate on cache-hot contiguous blocks.
    Space: O(N)  — 6 float32 arrays = 6 * 4 * N bytes ≈ 24 MB per 1M particles.
    """
    def __init__(self, n: int):
        # Positions  — uniform random over screen
        self.x  = rng.uniform(50, WIDTH  - 50, n).astype(np.float32)
        self.y  = rng.uniform(50, HEIGHT - 50, n).astype(np.float32)
        # Velocities — start near zero
        self.vx = rng.uniform(-20, 20, n).astype(np.float32)
        self.vy = rng.uniform(-20, 20, n).astype(np.float32)
        # Type index [0, NUM_TYPES)
        self.t  = rng.integers(0, NUM_TYPES, n, dtype=np.int32)

    def __len__(self):
        return len(self.x)


# ── Physics ───────────────────────────────────────────────────────────────────

def update_physics(ps: ParticleState, dt: float) -> None:
    """
    Vectorized Euler integration with inter-type forces.

    Full O(N²) pairwise forces are intractable at 1M particles.
    Strategy: sample a random subset of "influencer" particles each frame.
    This gives O(N * S) where S = SAMPLE_SIZE (≈1000) — a controlled
    approximation that still produces beautiful emergent behavior.

    Time complexity:  O(N * S) per frame
    Space complexity: O(S) extra for the sample indices
    """
    N = len(ps)
    S = min(1500, N)  # influencer sample size — tune for your M-chip tier

    # ── Sample influencer indices (O(S)) ──────────────────────────────────
    idx = rng.integers(0, N, S, dtype=np.int32)

    sx  = ps.x[idx]   # (S,)
    sy  = ps.y[idx]
    st  = ps.t[idx]

    # ── Compute pairwise displacements: (N, S) broadcast ─────────────────
    # dx[i, j] = sx[j] - ps.x[i]
    # This is the key vectorization: no Python loop over particles.
    dx = sx[np.newaxis, :] - ps.x[:, np.newaxis]   # (N, S)
    dy = sy[np.newaxis, :] - ps.y[:, np.newaxis]   # (N, S)

    # ── Distances (avoid sqrt where possible with r² cutoff) ─────────────
    r2  = dx * dx + dy * dy                         # (N, S)
    r   = np.sqrt(r2, dtype=np.float32)             # (N, S)

    # Mask particles within interaction radius; exclude self-distance ≈ 0
    mask = (r > 1.0) & (r < FORCE_RADIUS)           # (N, S) bool

    # ── Look up force strength from matrix ───────────────────────────────
    # FORCE_MATRIX[receiver_type, sender_type] broadcast: (N, S)
    fmat = FORCE_MATRIX[ps.t[:, np.newaxis], st[np.newaxis, :]]  # (N, S)

    # ── Accumulate force on each particle ────────────────────────────────
    # F = strength * direction_unit_vector, masked and summed over S
    safe_r = np.where(mask, r, 1.0)                 # avoid div-by-zero
    fx = np.where(mask, fmat * dx / safe_r, 0.0).sum(axis=1).astype(np.float32)
    fy = np.where(mask, fmat * dy / safe_r, 0.0).sum(axis=1).astype(np.float32)

    # ── Integrate velocities ─────────────────────────────────────────────
    # Time: O(N)
    scale = FORCE_STRENGTH * dt
    ps.vx += fx * scale
    ps.vy += fy * scale

    # Gravity
    ps.vy -= GRAVITY * dt

    # Friction damping
    ps.vx *= FRICTION
    ps.vy *= FRICTION

    # Speed clamp (prevents runaway particles)
    speed = np.sqrt(ps.vx**2 + ps.vy**2, dtype=np.float32)
    too_fast = speed > MAX_SPEED
    ps.vx = np.where(too_fast, ps.vx * MAX_SPEED / speed, ps.vx)
    ps.vy = np.where(too_fast, ps.vy * MAX_SPEED / speed, ps.vy)

    # ── Integrate positions ──────────────────────────────────────────────
    ps.x += ps.vx * dt
    ps.y += ps.vy * dt

    # ── Boundary: wrap (toroidal) — O(N) ─────────────────────────────────
    # Wrap is cheaper than bounce (no conditional branch per axis).
    np.clip(ps.x, 0, WIDTH,  out=ps.x)
    np.clip(ps.y, 0, HEIGHT, out=ps.y)
    # Reflect off walls
    hit_x = (ps.x <= 0) | (ps.x >= WIDTH)
    hit_y = (ps.y <= 0) | (ps.y >= HEIGHT)
    ps.vx = np.where(hit_x, -ps.vx, ps.vx)
    ps.vy = np.where(hit_y, -ps.vy, ps.vy)


# ── Rendering ─────────────────────────────────────────────────────────────────

def build_point_buffers(
    ps: ParticleState,
    ctx: arcade.ArcadeContext
) -> tuple[list, list]:
    """
    Build one GL point-list per type. Splitting by type lets us set
    color once per batch rather than per particle.

    Time:  O(N)  — one pass to split by type, one draw call per type
    Space: O(N)  — interleaved xy float32 vertex buffers
    """
    buffers = []
    for t in range(NUM_TYPES):
        mask = ps.t == t                     # bool array, O(N)
        xs = ps.x[mask]
        ys = ps.y[mask]
        if len(xs) == 0:
            buffers.append(None)
            continue
        # Interleave x,y into flat buffer: [x0,y0, x1,y1, ...]
        # np.column_stack then flatten: O(N_t) time+space
        coords = np.column_stack([xs, ys]).flatten().astype(np.float32)
        buffers.append(coords)
    return buffers


# ── Window ───────────────────────────────────────────────────────────────────

class ParticleWindow(arcade.Window):

    def __init__(self):
        super().__init__(WIDTH, HEIGHT, "✦ Particle Field", update_rate=1/TARGET_FPS)
        self.set_vsync(True)
        arcade.set_background_color((0, 0, 0))

        self.ps = ParticleState(NUM_PARTICLES)
        self.frame = 0

        # GL renderer — instantiated here because self.ctx is now live.
        # Falls back to arcade.draw_points if particle_gl.py is absent.
        self._gl_renderer = (
            GLParticleRenderer(self.ctx, NUM_PARTICLES, NUM_TYPES, TYPE_COLORS)
            if _GL_AVAILABLE else None
        )

        # Fade overlay: semi-transparent black rect drawn each frame.
        # Motion-blur trick — O(1) GPU cost.
        # Modern Arcade requires sprites to be drawn via a SpriteList, not .draw() directly.
        _blur_sprite = arcade.SpriteSolidColor(WIDTH, HEIGHT, color=(0, 0, 0, BLUR_ALPHA))
        _blur_sprite.center_x = WIDTH // 2
        _blur_sprite.center_y = HEIGHT // 2
        self._blur_list = arcade.SpriteList()
        self._blur_list.append(_blur_sprite)

        # Stats
        self._fps_label = arcade.Text("", 10, HEIGHT - 24, (200, 200, 200), 14)

    def on_update(self, delta_time: float):
        """O(N * S) physics update per frame."""
        update_physics(self.ps, DT)
        self.frame += 1

    def on_draw(self):
        """
        Rendering pipeline:
          1. Draw blur overlay (fades previous frame — motion trails).
          2. For each type: draw all particles as a point batch.
          3. HUD overlay.

        Total draw cost: O(N) vertex upload + O(K) draw calls.
        """
        # Step 1: motion blur overlay — do NOT self.clear() here!
        self._blur_list.draw()

        # Step 2: draw all particles in one GL call — O(N) VBO upload, O(1) draw.
        # GLParticleRenderer handles type-color encoding per vertex in the shader,
        # so we need no per-type loop here.
        if self._gl_renderer is not None:
            self._gl_renderer.draw(self.ps)
        else:
            # Fallback: arcade.draw_points — correct but slow above ~300K.
            for t in range(NUM_TYPES):
                mask = self.ps.t == t
                xs, ys = self.ps.x[mask], self.ps.y[mask]
                if len(xs):
                    arcade.draw_points(
                        list(zip(xs.tolist(), ys.tolist())),
                        color=TYPE_COLORS[t],
                        size=POINT_SIZE,
                    )

        # Step 3: HUD
        fps = arcade.get_fps()
        self._fps_label.value = (
            f"N={NUM_PARTICLES:,}  FPS={fps:.0f}  "
            f"frame={self.frame}"
        )
        self._fps_label.draw()

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.close()
        elif key == arcade.key.R:
            # Reset particles — O(N)
            self.ps = ParticleState(NUM_PARTICLES)
        elif key == arcade.key.SPACE:
            # Randomize force matrix — produces totally new behavior
            global FORCE_MATRIX
            FORCE_MATRIX = (rng.random((NUM_TYPES, NUM_TYPES)) * 2 - 1).astype(np.float32)


def main():
    win = ParticleWindow()
    arcade.run()


if __name__ == "__main__":
    main()