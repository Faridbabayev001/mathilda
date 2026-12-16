from manim import *

from shared.style import *


def fmt(v: float, d: int = 2) -> str:
    """A decimal with a comma: 0{,}50."""
    return f"{abs(v):.{d}f}".replace(".", "{,}")


class SinCosSquares(Scene):
    """The right triangle inside the unit circle: legs |cos θ| and |sin θ|, hypotenuse 1, so sin² + cos² = 1 for every θ."""

    def construct(self):
        R = 2.6
        C = np.array([-3.4, -0.2, 0])
        circle = Circle(radius=R, color=MUTED, stroke_width=4).move_to(C)
        cross = VGroup(Line(C + LEFT * (R + 0.3), C + RIGHT * (R + 0.3), color=MUTED, stroke_width=2),
                       Line(C + DOWN * (R + 0.3), C + UP * (R + 0.3), color=MUTED, stroke_width=2))
        self.play(Create(circle), Create(cross))

        t = ValueTracker(35.0)  # degrees
        ang = lambda: t.get_value() * DEGREES
        P = lambda: C + R * np.array([np.cos(ang()), np.sin(ang()), 0])
        F = lambda: np.array([P()[0], C[1], 0])

        def tri():
            p, f = P(), F()
            fill = Polygon(C, f, p, stroke_width=0, fill_color=PRIMARY, fill_opacity=0.15)
            cos_l = Line(C, f, color=PRIMARY, stroke_width=7)
            sin_l = Line(f, p, color=SECONDARY, stroke_width=7)
            hyp = Line(C, p, color=ACCENT, stroke_width=6)
            sx = -np.sign(f[0] - C[0]) or 1
            sy = np.sign(p[1] - f[1]) or 1
            s = 0.22
            corner = VMobject(color=TEXT_COLOR, stroke_width=2).set_points_as_corners(
                [f + RIGHT * sx * s, f + RIGHT * sx * s + UP * sy * s, f + UP * sy * s])
            lc = MathTex(r"\cos\theta", color=PRIMARY, font_size=34).next_to(cos_l, DOWN * sy, buff=0.15)
            ls = MathTex(r"\sin\theta", color=SECONDARY, font_size=34).next_to(sin_l, RIGHT * -sx, buff=0.12)
            n = rotate_vector((p - C) / R, PI / 2) * (1 if sx * sy < 0 else -1)
            l1 = MathTex("1", color=ACCENT, font_size=36).move_to((C + p) / 2 + n * 0.3)
            return VGroup(fill, cos_l, sin_l, hyp, corner, lc, ls, l1, Dot(p, color=ACCENT, radius=0.1))

        triangle = always_redraw(tri)
        self.play(FadeIn(triangle))

        law = MathTex(r"\sin^2\theta", "+", r"\cos^2\theta", "=", "1", font_size=TITLE_SIZE - 4)
        law[0].set_color(SECONDARY)
        law[2].set_color(PRIMARY)
        law[4].set_color(ACCENT)
        law.move_to(RIGHT * 3.7 + UP * 2.2)
        self.play(Write(law))

        def numbers():
            s2 = round(np.sin(ang()) ** 2, 2)
            c2 = 1 - s2
            g = VGroup(MathTex(rf"\theta = {round(t.get_value())}^\circ", color=TEXT_COLOR, font_size=BODY_SIZE),
                       MathTex(fmt(s2), "+", fmt(c2), "=", "1", font_size=BODY_SIZE + 4))
            g[1][0].set_color(SECONDARY)
            g[1][2].set_color(PRIMARY)
            g[1][4].set_color(ACCENT)
            return g.arrange(DOWN, buff=0.45).move_to(RIGHT * 3.7 + DOWN * 0.3)

        nums = always_redraw(numbers)
        self.play(FadeIn(nums))
        for target in (70, 140, 215, 300, 395):
            self.play(t.animate.set_value(target), run_time=1.7, rate_func=smooth)
            self.wait(0.4)
        self.play(Circumscribe(law, color=ACCENT))
        self.wait(1.5)
