from manim import *

from shared.style import *

CS = [-2, -1, 0, 1, 2]
COLORS = [MUTED, PRIMARY, ACCENT, SECONDARY, HIGHLIGHT]


class FamilyOfCurves(Scene):
    """F(x) = x²/2 + C: the curves are vertical shifts of each other and have the same slope f(x) = x at every x."""

    def construct(self):
        axes = Axes(x_range=[-3, 3, 1], y_range=[-2.8, 4.5, 1], x_length=8, y_length=7, tips=False,
                    axis_config={"color": MUTED}).shift(LEFT * 2.3)
        self.play(Create(axes))
        curves = VGroup(*[axes.plot(lambda x, c=c: x ** 2 / 2 + c, x_range=[-2.9, 2.9], color=col, stroke_width=4)
                          for c, col in zip(CS, COLORS)])
        labs = VGroup(*[MathTex(rf"C = {c}", color=col, font_size=28).next_to(axes.c2p(2.9, 2.9 ** 2 / 2 + c), RIGHT, buff=0.1)
                        for c, col in zip(CS, COLORS) if 2.9 ** 2 / 2 + c < 4.6])
        main = curves[2]
        self.play(Create(main))
        self.play(LaggedStart(*[TransformFromCopy(main, c) for i, c in enumerate(curves) if i != 2], lag_ratio=0.2), run_time=2)
        self.play(FadeIn(labs))

        x = ValueTracker(-2.0)

        def tangents():
            x0 = x.get_value()
            k = x0
            g = VGroup()
            for c, col in zip(CS, COLORS):
                y0 = x0 ** 2 / 2 + c
                if y0 > 4.5:
                    continue
                g.add(Line(axes.c2p(x0 - 0.5, y0 - 0.5 * k), axes.c2p(x0 + 0.5, y0 + 0.5 * k), color=TEXT_COLOR, stroke_width=4),
                      Dot(axes.c2p(x0, y0), color=col, radius=0.07))
            g.add(DashedLine(axes.c2p(x0, -2.8), axes.c2p(x0, 4.5), color=MUTED, stroke_width=1.5))
            return g

        tg = always_redraw(tangents)
        self.play(FadeIn(tg))
        self.play(x.animate.set_value(2.0), run_time=4, rate_func=smooth)
        self.play(x.animate.set_value(1.0), run_time=1.5)

        eq = VGroup(MathTex(r"F(x) = \tfrac12 x^2 + C", font_size=BODY_SIZE + 4),
                    MathTex(r"F'(x) = x", color=ACCENT, font_size=BODY_SIZE + 4),
                    MathTex(r"\int x\,dx = \tfrac12 x^2 + C", font_size=BODY_SIZE + 4))
        eq.arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(RIGHT * 4.3 + UP * 0.5)
        for e in eq:
            self.play(Write(e))
        self.wait(2)
