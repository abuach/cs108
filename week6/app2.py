from vispy import app, scene
import numpy as np

# --- Canvas ---
canvas = scene.SceneCanvas(
    title='INSANE Nebula',
    bgcolor='#000008',
    size=(1000, 700),
    show=True
)

view = canvas.central_widget.add_view()
view.camera = scene.TurntableCamera(fov=60, distance=10, elevation=20)

# --- Particle system ---
N = 8000

pos = (np.random.randn(N, 3) * 0.5).astype(np.float32)
vel = (np.random.randn(N, 3) * 0.01).astype(np.float32)

# Trail buffer
TRAIL = 6
trail_pos = np.repeat(pos[:, np.newaxis, :], TRAIL, axis=1)

# --- Color setup ---
colors = np.zeros((N, 4), dtype=np.float32)
colors[:, 0] = 0.3
colors[:, 2] = 1.0
colors[:, 3] = 0.6

markers = scene.visuals.Markers(parent=view.scene)
markers.set_gl_state('translucent', blend=True, depth_test=False)

# --- Dynamics ---
def update_particles():
    global pos, vel, trail_pos

    # --- swirl force ---
    theta = 0.02
    cos_t, sin_t = np.cos(theta), np.sin(theta)

    x = pos[:, 0].copy()
    y = pos[:, 1].copy()

    pos[:, 0] = cos_t * x - sin_t * y
    pos[:, 1] = sin_t * x + cos_t * y

    # --- gravity toward center ---
    center = np.array([0, 0, 0], dtype=np.float32)
    direction = center - pos
    dist = np.linalg.norm(direction, axis=1, keepdims=True) + 1e-5
    force = direction / dist

    vel += force * 0.002

    # --- turbulence ---
    vel += (np.random.randn(N, 3) * 0.001).astype(np.float32)

    # --- update positions ---
    pos += vel

    # --- damp velocities ---
    vel *= 0.995

    # --- wrap / bounce ---
    mask = np.abs(pos) > 6
    pos[mask] *= -0.5
    vel[mask] *= -0.3

    # --- update trails ---
    trail_pos[:, 1:] = trail_pos[:, :-1]
    trail_pos[:, 0] = pos


def update_visuals(t):
    global colors

    # Depth-based size
    z = pos[:, 2]
    size = 2 + (1 - np.tanh(np.abs(z))) * 6

    # Color cycling
    colors[:, 0] = 0.5 + 0.5 * np.sin(t * 0.5 + pos[:, 0])
    colors[:, 1] = 0.3 + 0.3 * np.sin(t * 0.3 + pos[:, 1])
    colors[:, 2] = 1.0

    # Flatten trails for rendering
    trail_flat = trail_pos.reshape(-1, 3)

    # Fade older trail points
    trail_colors = np.repeat(colors, TRAIL, axis=0)
    fade = np.linspace(1.0, 0.05, TRAIL)
    trail_colors *= np.repeat(fade, N).reshape(-1, 1)

    markers.set_data(
        pos=trail_flat,
        face_color=trail_colors,
        size=np.repeat(size, TRAIL),
        edge_width=0
    )


# --- Animation ---
t = 0.0

def on_timer(event):
    global t

    update_particles()
    update_visuals(t)

    # slow camera orbit
    view.camera.azimuth += 0.1

    t += 0.016
    canvas.update()


timer = app.Timer(1/60, connect=on_timer, start=True)

if __name__ == '__main__':
    app.run()