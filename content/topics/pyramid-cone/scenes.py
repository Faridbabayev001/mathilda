from manim import *

from shared.style import *

S = 2.4
COLS = [PRIMARY, SECONDARY, ACCENT]


class ThreeFillCube(ThreeDScene):
    """A cube splits into three equal pyramids sharing one corner: each pyramid is one third of the prism."""

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-40 * DEGREES, zoom=0.95)
        o = np.array([-S / 2, -S / 2, -S / 2])
        P = lambda x, y, z: o + S * np.array([x, y, z], dtype=float)
        apex = P(1, 1, 1)
        bases = [
            [P(0, 0, 0), P(1, 0, 0), P(1, 1, 0), P(0, 1, 0)],  # bottom z = 0
            [P(0, 0, 0), P(0, 1, 0), P(0, 1, 1), P(0, 0, 1)],  # left x = 0
            [P(0, 0, 0), P(1, 0, 0), P(1, 0, 1), P(0, 0, 1)],  # front y = 0
        ]
        pyramids = VGroup()
        for base, c in zip(bases, COLS):
            verts = base + [apex]
            faces = [[0, 1, 2, 3], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]
            pyr = Polyhedron(verts, faces, faces_config={"fill_color": c, "fill_opacity": 0.75, "stroke_color": TEXT_COLOR, "stroke_width": 1.5},
                             graph_config={"vertex_config": {"radius": 0.001, "fill_opacity": 0}, "edge_config": {"stroke_width": 0}})
            pyramids.add(pyr)
        cube = Cube(side_length=S, fill_opacity=0.0, stroke_color=TEXT_COLOR, stroke_width=2)
        self.play(Create(cube))
        self.play(FadeIn(pyramids))
        self.begin_ambient_camera_rotation(rate=0.15)
        dirs = [IN, LEFT, DOWN]
        self.play(*[p.animate.shift(d * 1.4) for p, d in zip(pyramids, dirs)], run_time=2)
        self.wait(1)
        f = MathTex(r"V = \frac{1}{3}\,S\,h", font_size=TITLE_SIZE, color=TEXT_COLOR).to_corner(UR, buff=0.6)
        self.add_fixed_in_frame_mobjects(f)
        self.play(Write(f))
        self.wait(1.5)
        self.play(*[p.animate.shift(-d * 1.4) for p, d in zip(pyramids, dirs)], run_time=2)
        self.wait(2)
        self.stop_ambient_camera_rotation()
