from manim import *

from shared.style import *

C = 0.55                       # cell size
D = np.array([0.32, 0.24, 0])  # depth step per cell (oblique projection)


def face(p0, u, v, n, color, opacity):
    """A face spanned by u and v (one cell each), n×n cells, starting at p0."""
    poly = Polygon(p0, p0 + n * u, p0 + n * u + n * v, p0 + n * v, color=TEXT_COLOR, stroke_width=2,
                   fill_color=color, fill_opacity=opacity)
    lines = VGroup(*[Line(p0 + k * u, p0 + k * u + n * v, stroke_width=1.5, color=TEXT_COLOR) for k in range(1, n)],
                   *[Line(p0 + k * v, p0 + k * v + n * u, stroke_width=1.5, color=TEXT_COLOR) for k in range(1, n)])
    return VGroup(poly, lines)


class SquareAndCube(Scene):
    """3, then 3·3 = 9 as a square, then 3·3·3 = 27 as a cube."""

    def construct(self):
        origin = LEFT * 4.6 + DOWN * 1.6
        R, U = RIGHT * C, UP * C

        row = VGroup(*[Square(C, color=TEXT_COLOR, stroke_width=2, fill_color=PRIMARY, fill_opacity=0.6)
                       .move_to(origin + R * (i + 0.5) + U * 0.5) for i in range(3)])
        f1 = MathTex("3^1", "=", "3", font_size=TITLE_SIZE)
        f1[0].set_color(PRIMARY)
        f1.move_to(RIGHT * 3.2 + UP * 2.2)
        self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in row], lag_ratio=0.2), Write(f1))
        self.wait(0.5)

        rows = VGroup(row, *[row.copy().shift(U * k) for k in (1, 2)])
        self.play(LaggedStart(*[TransformFromCopy(row, r) for r in rows[1:]], lag_ratio=0.4), run_time=1.4)
        self.play(rows.animate.set_fill(SECONDARY, 0.6))
        f2 = MathTex("3^2", "=", r"3 \cdot 3", "=", "9", font_size=TITLE_SIZE)
        f2[0].set_color(SECONDARY)
        f2.next_to(f1, DOWN, buff=0.6, aligned_edge=LEFT)
        self.play(Write(f2))
        self.wait(0.5)

        # The square becomes the front of a cube
        front = face(origin, R, U, 3, ACCENT, 0.55)
        top = face(origin + 3 * U, R, D, 3, ACCENT, 0.35)
        side = face(origin + 3 * R, D, U, 3, ACCENT, 0.2)
        self.play(ReplacementTransform(rows, front))
        layers = VGroup()
        for k in range(1, 3):
            layer = front.copy().set_fill(opacity=0.15).shift(D * k)
            layers.add(layer)
        self.play(LaggedStart(*[FadeIn(l, shift=D) for l in layers], lag_ratio=0.4), run_time=1.2)
        self.play(FadeOut(layers), FadeIn(top), FadeIn(side), run_time=0.8)
        f3 = MathTex("3^3", "=", r"3 \cdot 3 \cdot 3", "=", "27", font_size=TITLE_SIZE)
        f3[0].set_color(ACCENT)
        f3.next_to(f2, DOWN, buff=0.6, aligned_edge=LEFT)
        self.play(Write(f3))

        rule = MathTex(r"a^n = \underbrace{a \cdot a \cdots a}_{n}", font_size=BODY_SIZE, color=PRIMARY)
        rule.next_to(f3, DOWN, buff=0.8, aligned_edge=LEFT)
        self.play(Write(rule))
        self.wait(2)
