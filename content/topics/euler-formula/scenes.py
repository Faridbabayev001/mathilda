from manim import *

from shared.style import *


def fmt(v, d=2):
    s = f"{v:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace(".", "{,}")


class WalkAroundCircle(Scene):
    """e^{i theta} walks around the unit circle; its shadows are cos theta and sin theta; e^{i pi} = -1."""

    def construct(self):
        R = 2.5
        c = LEFT * 3.2 + DOWN * 0.2
        axes = VGroup(Line(c + LEFT * 3.1, c + RIGHT * 3.1, color=TEXT_COLOR, stroke_width=2),
                      Line(c + DOWN * 3.1, c + UP * 3.1, color=TEXT_COLOR, stroke_width=2))
        circle = Circle(radius=R, color=MUTED, stroke_width=3).move_to(c)
        ticks = VGroup(
            MathTex("1", font_size=30).next_to(c + RIGHT * R, DR, buff=0.08),
            MathTex("-1", font_size=30).next_to(c + LEFT * R, DL, buff=0.08),
            MathTex("i", font_size=30).next_to(c + UP * R, UR, buff=0.08),
            MathTex("-i", font_size=30).next_to(c + DOWN * R, DR, buff=0.08),
        )
        self.play(Create(axes), Create(circle), FadeIn(ticks))

        th = ValueTracker(0.001)

        def pt():
            t = th.get_value()
            return c + R * np.array([np.cos(t), np.sin(t), 0])

        radius = always_redraw(lambda: Line(c, pt(), color=TEXT_COLOR, stroke_width=3))
        arc = always_redraw(lambda: Arc(radius=R, start_angle=0, angle=th.get_value(), arc_center=c,
                                        color=ACCENT, stroke_width=7))
        cos_l = always_redraw(lambda: Line(c, np.array([pt()[0], c[1], 0]), color=SECONDARY, stroke_width=6))
        sin_l = always_redraw(lambda: Line(np.array([pt()[0], c[1], 0]), pt(), color=PRIMARY, stroke_width=6))
        dot = always_redraw(lambda: Dot(pt(), color=ACCENT, radius=0.12))

        euler = MathTex(r"e^{i\theta}", "=", r"\cos\theta", "+", r"i\sin\theta", font_size=50)
        euler[0].set_color(ACCENT)
        euler[2].set_color(SECONDARY)
        euler[4].set_color(PRIMARY)
        euler.move_to(RIGHT * 3.6 + UP * 2.8)
        theta = always_redraw(lambda: MathTex(r"\theta = " + fmt(th.get_value()), font_size=44)
                              .next_to(euler, DOWN, buff=0.5))
        cs = always_redraw(lambda: VGroup(
            MathTex(r"\cos\theta = " + fmt(np.cos(th.get_value())), font_size=38, color=SECONDARY),
            MathTex(r"\sin\theta = " + fmt(np.sin(th.get_value())), font_size=38, color=PRIMARY),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(euler, DOWN, buff=1.3))
        self.play(Write(euler))
        self.add(arc, cos_l, sin_l, radius, dot, theta, cs)
        self.play(th.animate.set_value(PI / 2), run_time=2.2, rate_func=linear)
        e1 = MathTex(r"e^{i\pi/2} = i", font_size=42, color=ACCENT).move_to(RIGHT * 3.6 + DOWN * 1.0)
        self.play(Write(e1))
        self.play(th.animate.set_value(PI), run_time=2.2, rate_func=linear)
        e2 = MathTex(r"e^{i\pi} = -1", font_size=42, color=ACCENT).next_to(e1, DOWN, buff=0.35)
        self.play(Write(e2))
        self.wait(0.4)
        self.play(th.animate.set_value(TAU - 0.001), run_time=4.0, rate_func=linear)
        e3 = MathTex(r"e^{2\pi i} = 1", font_size=42, color=ACCENT).next_to(e2, DOWN, buff=0.35)
        self.play(Write(e3))
        self.wait(0.4)
        final = MathTex(r"e^{i\pi} + 1 = 0", font_size=64, color=ACCENT).move_to(RIGHT * 3.6 + DOWN * 1.6)
        self.play(FadeOut(VGroup(e1, e2, e3)), FadeIn(final, scale=1.3))
        self.play(Circumscribe(final, color=ACCENT))
        self.wait(1.2)
