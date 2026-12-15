from manim import *

from shared.style import *

A, B = 2.0, 1.0
COLORS = {0: PRIMARY, 1: SECONDARY, 2: ACCENT, 3: HIGHLIGHT}  # by how many sides are b


class CubeSplits(ThreeDScene):
    """(a + b)³ falls apart into a³, three a²b, three ab² and b³."""

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES, zoom=0.62)
        blocks = VGroup()
        kinds = []
        S = A + B
        for i in (0, 1):
            for j in (0, 1):
                for k in (0, 1):
                    dims = [A if i == 0 else B, A if j == 0 else B, A if k == 0 else B]
                    center = np.array([
                        (A / 2 if i == 0 else A + B / 2) - S / 2,
                        (A / 2 if j == 0 else A + B / 2) - S / 2,
                        (A / 2 if k == 0 else A + B / 2) - S / 2,
                    ])
                    nb = i + j + k
                    p = Prism(dimensions=dims, fill_color=MUTED, fill_opacity=0.85, stroke_color=TEXT_COLOR, stroke_width=1)
                    p.move_to(center)
                    p.direction = np.sign(center)
                    blocks.add(p)
                    kinds.append(nb)

        title = MathTex("(a+b)^3", font_size=TITLE_SIZE, color=TEXT_COLOR).to_corner(UL, buff=0.6)
        self.add_fixed_in_frame_mobjects(title)
        self.play(FadeIn(blocks), Write(title))
        self.begin_ambient_camera_rotation(rate=0.12)
        self.wait(1)

        self.play(*[b.animate.set_fill(COLORS[n], 0.85) for b, n in zip(blocks, kinds)], run_time=1.2)
        self.play(*[b.animate.shift(b.direction * 0.8) for b in blocks], run_time=1.8)
        self.wait(1)

        formula = MathTex("(a+b)^3", "=", "a^3", "+", "3a^2b", "+", "3ab^2", "+", "b^3", font_size=BODY_SIZE + 4)
        for idx, n in ((2, 0), (4, 1), (6, 2), (8, 3)):
            formula[idx].set_color(COLORS[n])
        formula.to_edge(DOWN, buff=0.5)
        self.add_fixed_in_frame_mobjects(formula)
        self.play(Write(formula), run_time=2)
        self.wait(4)
        self.stop_ambient_camera_rotation()
        self.play(*[b.animate.shift(-b.direction * 0.8) for b in blocks], run_time=1.5)
        self.wait(1.5)
