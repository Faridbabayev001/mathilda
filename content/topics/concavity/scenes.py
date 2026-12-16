from manim import *

from shared.style import *

f = lambda x: (x ** 3) / 3 - x
df = lambda x: x ** 2 - 1
d2f = lambda x: 2 * x


class TangentTurns(Scene):
    """Riding along the curve, the tangent turns clockwise where f″ < 0 and counter-clockwise where f″ > 0."""

    def construct(self):
        axes = Axes(x_range=[-2.4, 2.4, 1], y_range=[-1.6, 1.6, 1], x_length=8.6, y_length=5.6, tips=False,
                    axis_config={"color": MUTED}).shift(LEFT * 2.2 + DOWN * 0.2)
        left = axes.plot(f, x_range=[-2.3, 0], color=HIGHLIGHT, stroke_width=6)
        right = axes.plot(f, x_range=[0, 2.3], color=SECONDARY, stroke_width=6)
        self.play(Create(axes))
        self.play(Create(left), Create(right), run_time=2)

        x = ValueTracker(-2.0)

        def tangent():
            x0 = x.get_value()
            k = df(x0)
            p = axes.c2p(x0, f(x0))
            dir_scene = axes.c2p(x0 + 1, f(x0) + k) - p
            dir_scene = dir_scene / np.linalg.norm(dir_scene) * 1.4
            c = HIGHLIGHT if x0 < -0.02 else SECONDARY if x0 > 0.02 else ACCENT
            return VGroup(Line(p - dir_scene, p + dir_scene, color=ACCENT, stroke_width=4), Dot(p, color=c, radius=0.1))

        def turn_icon():
            x0 = x.get_value()
            if abs(x0) < 0.05:
                return MathTex(r"f''(x) = 0", color=ACCENT, font_size=40).move_to(RIGHT * 4.4 + DOWN * 1.2)
            if x0 < 0:
                return VGroup(MathTex(r"\circlearrowright", color=HIGHLIGHT, font_size=90),
                              MathTex(r"f''(x) < 0", color=HIGHLIGHT, font_size=40)).arrange(DOWN, buff=0.3).move_to(RIGHT * 4.4 + DOWN * 1.2)
            return VGroup(MathTex(r"\circlearrowleft", color=SECONDARY, font_size=90),
                          MathTex(r"f''(x) > 0", color=SECONDARY, font_size=40)).arrange(DOWN, buff=0.3).move_to(RIGHT * 4.4 + DOWN * 1.2)

        tan = always_redraw(tangent)
        icon = always_redraw(turn_icon)
        formula = VGroup(MathTex(r"f(x) = \tfrac13 x^3 - x", font_size=38),
                         MathTex(r"f''(x) = 2x", font_size=38)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 4.4 + UP * 2.2)
        self.play(FadeIn(tan), FadeIn(icon), Write(formula))
        self.play(x.animate.set_value(-0.0), run_time=3.5, rate_func=linear)
        infl = Dot(axes.c2p(0, 0), color=ACCENT, radius=0.14)
        self.play(FadeIn(infl, scale=2))
        self.wait(0.6)
        self.play(x.animate.set_value(2.0), run_time=3.5, rate_func=linear)

        cups = VGroup(MathTex(r"\frown", color=HIGHLIGHT, font_size=80).move_to(axes.c2p(-1, 1.25)),
                      MathTex(r"\smile", color=SECONDARY, font_size=80).move_to(axes.c2p(1, -1.25)))
        self.play(FadeIn(cups))
        self.wait(2)
