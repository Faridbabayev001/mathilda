from manim import *

from shared.style import *


class TwoFillTheOuter(Scene):
    """The exterior angle at C is filled exactly by copies of the two interior angles at A and B."""

    def construct(self):
        A, B, C = np.array([-5.2, -1.8, 0]), np.array([-1.0, 1.8, 0]), np.array([0.2, -1.8, 0])
        tri = Polygon(A, B, C, color=TEXT_COLOR, stroke_width=5)
        ext = Line(C, C + RIGHT * 3.4, color=TEXT_COLOR, stroke_width=5)
        self.play(Create(tri))
        self.play(Create(ext))
        r = 0.8
        ang = lambda v: np.arctan2(v[1], v[0])
        a0, a1 = ang(C - A), ang(B - A)
        alpha = Sector(radius=r, start_angle=a0, angle=a1 - a0, arc_center=A, color=PRIMARY, fill_opacity=0.85, stroke_width=0)
        b0, b1 = ang(C - B), ang(A - B)
        beta = Sector(radius=r, start_angle=b1, angle=(b0 - b1) % TAU, arc_center=B, color=SECONDARY, fill_opacity=0.85, stroke_width=0)
        e0, e1 = 0, ang(B - C)
        outer = Sector(radius=r + 0.35, start_angle=e0, angle=e1, arc_center=C, color=ACCENT, fill_opacity=0.35, stroke_width=0)
        la = MathTex(r"\alpha", color=PRIMARY).move_to(A + 1.2 * np.array([np.cos((a0 + a1) / 2), np.sin((a0 + a1) / 2), 0]))
        lb = MathTex(r"\beta", color=SECONDARY).move_to(B + DOWN * 1.25 + RIGHT * 0.05)
        self.play(FadeIn(alpha), FadeIn(beta), Write(la), Write(lb))
        self.play(FadeIn(outer))
        lx = MathTex(r"\delta", color=ACCENT).move_to(C + 1.7 * np.array([np.cos(e1 / 2), np.sin(e1 / 2), 0]))
        self.play(Write(lx))

        # α slides to C (corresponding angle: AB ∥ line through C); β turns to fill the rest (alternate angle)
        ca = alpha.copy()
        self.play(ca.animate.shift(C - A), run_time=1.5)
        cb = beta.copy()
        self.play(cb.animate.rotate(PI, about_point=(B + C) / 2), run_time=1.5)
        res = MathTex(r"\delta", "=", r"\alpha", "+", r"\beta", font_size=TITLE_SIZE).move_to(RIGHT * 4.0 + UP * 2.6)
        res[0].set_color(ACCENT)
        res[2].set_color(PRIMARY)
        res[4].set_color(SECONDARY)
        self.play(Write(res))
        self.wait(2)
