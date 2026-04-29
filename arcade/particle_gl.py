"""
particle_gl.py — Drop-in GL renderer for particle_sim.py
Use this when arcade.draw_points becomes the bottleneck (>500K particles).

Replaces on_draw() with raw OpenGL:
  - Single VBO upload per frame (N * 2 floats)
  - One draw call for all particles (type/color encoded per vertex)
  - Custom GLSL shader: bloom glow in fragment shader

Time:  O(N) VBO write + O(1) draw call (GPU parallel)
Space: O(N) float32 VBO on GPU (≈8 MB per 1M particles at xy+color)

Usage:
    from particle_gl import GLParticleRenderer
    renderer = GLParticleRenderer(window.ctx, NUM_PARTICLES, NUM_TYPES, TYPE_COLORS)
    # in on_draw():
    renderer.draw(ps)
"""

import numpy as np
import arcade
import arcade.gl as gl
from particle_sim import ParticleState, NUM_TYPES, TYPE_COLORS


VERTEX_SHADER = """
#version 330 core
in vec2 in_pos;
in vec4 in_color;

out vec4 frag_color;

uniform vec2 screen_size;

void main() {
    // Convert pixel coords to NDC [-1, 1]
    vec2 ndc = (in_pos / screen_size) * 2.0 - 1.0;
    gl_Position = vec4(ndc, 0.0, 1.0);
    gl_PointSize = 2.0;
    frag_color = in_color;
}
"""

FRAGMENT_SHADER = """
#version 330 core
in vec4 frag_color;
out vec4 out_color;

void main() {
    // Soft circular point with bloom glow
    vec2 coord = gl_PointCoord - 0.5;
    float r = length(coord) * 2.0;
    float alpha = frag_color.a * (1.0 - smoothstep(0.4, 1.0, r));
    out_color = vec4(frag_color.rgb, alpha);
}
"""


class GLParticleRenderer:
    """
    Manages a single VAO+VBO that is re-uploaded each frame.

    Design choice: map() / write() is faster than glBufferData on Apple Silicon
    because Metal/MoltenVK uses shared memory — no CPU→GPU DMA copy needed.
    """

    def __init__(self, ctx: arcade.ArcadeContext, n: int, num_types: int, colors):
        self.ctx = ctx
        self.n = n
        self.num_types = num_types

        # Pre-build per-particle color array indexed by type — O(N)
        # Shape: (N, 4) float32 in [0,1]. Built once; types don't change.
        # Space: O(N)
        color_arr = np.array(colors, dtype=np.float32) / 255.0  # (K, 4)
        self._colors = color_arr  # stored for rebuild on type change

        # Combined VBO layout: [x, y, r, g, b, a] per particle
        # Interleaved so GPU fetches one cache line per vertex.
        self._buf_data = np.zeros((n, 6), dtype=np.float32)

        # Vertex buffer — dynamic (rewritten every frame)
        self._vbo = ctx.buffer(data=self._buf_data.tobytes(), usage=gl.DYNAMIC_DRAW)

        self._program = ctx.program(
            vertex_shader=VERTEX_SHADER,
            fragment_shader=FRAGMENT_SHADER,
        )
        self._geometry = ctx.geometry(
            [gl.BufferDescription(
                self._vbo,
                "2f 4f",              # 2 floats pos, 4 floats color
                ["in_pos", "in_color"],
            )],
        )

        self._program["screen_size"] = (ctx.screen.width, ctx.screen.height)

    def draw(self, ps: ParticleState) -> None:
        """
        Upload particle positions + colors to GPU and draw.

        Time:  O(N) — one numpy column write + one buffer upload
        Space: O(N) — reuses pre-allocated _buf_data
        """
        # Fill xy columns in-place — avoids re-allocation
        self._buf_data[:, 0] = ps.x
        self._buf_data[:, 1] = ps.y

        # Assign type colors — fancy indexing, O(N)
        self._buf_data[:, 2:] = self._colors[ps.t]

        # Upload to GPU VBO
        self._vbo.write(self._buf_data.tobytes())

        # Single draw call — GPU handles parallelism
        self._geometry.render(self._program, mode=self.ctx.POINTS, vertices=self.n)