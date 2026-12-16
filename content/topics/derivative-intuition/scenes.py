from manim import *

from shared.style import *

f = lambda x: 0.5 * x ** 2
df = lambda x: x
X0 = 1.0


def fmt(v: float, d: int = 2) -> str:
    """A decimal with a comma: 1{,}05."""
    s = f"{v:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace(".", "{,}")


class SecantToTangent(Scene):
    """The secant through P and Q turns into the tangent as Q slides to P; then the tangent's slope is plotted as f′."""

    def construct(self):
        axes = Axes(x_range=[-2.5, 2.5, 1], y_range=[-0.5, 3.2, 1], x_length=6.4, y_length=4.4, tips=False,
                    axis_config={"color": MUTED}).to_corner(UL, buff=0.5).shift(DOWN * 0.3)
        graph = axes.plot(f, x_range=[-2.4, 2.4], color=PRIMARY, stroke_width=5)
        flab = MathTex(r"f(x) = \tfrac12 x^2", color=PRIMARY, font_size=36).next_to(axes, UP, buff=0.1)
        self.play(Create(axes), Create(graph), Write(flab))

        h = ValueTracker(1.3)
        P = axes.c2p(X0, f(X0))
        Q = lambda: axes.c2p(X0 + h.get_value(), f(X0 + h.get_value()))
        slope = lambda: (f(X0 + h.get_value()) - f(X0)) / h.get_value()

        def secant():
            k = slope()
            x1, x2 = X0 - 1.6, X0 + 1.6
            line = Line(axes.c2p(x1, f(X0) + k * (x1 - X0)), axes.c2p(x2, f(X0) + k * (x2 - X0)), color=ACCENT, stroke_width=4)
            run = DashedLine(P, axes.c2p(X0 + h.get_value(), f(X0)), color=MUTED, stroke_width=2)
            rise = DashedLine(axes.c2p(X0 + h.get_value(), f(X0)), Q(), color=MUTED, stroke_width=2)
            return VGroup(line, run, rise, Dot(P, color=TEXT_COLOR, radius=0.09), Dot(Q(), color=ACCENT, radius=0.09))

        sec = always_redraw(secant)
        readout = always_redraw(lambda: MathTex(r"\frac{\Delta y}{\Delta x} = " + fmt(slope()), font_size=BODY_SIZE + 2)
                                .move_to(RIGHT * 3.7 + UP * 2.2))
        hl = always_redraw(lambda: MathTex(r"\Delta x = " + fmt(h.get_value()), color=MUTED, font_size=36)
                           .move_to(RIGHT * 3.7 + UP * 1.1))
        self.play(FadeIn(sec), FadeIn(readout), FadeIn(hl))
        self.play(h.animate.set_value(0.01), run_time=3.5, rate_func=smooth)
        res = MathTex(r"f'(1) = 1", color=ACCENT, font_size=BODY_SIZE + 6).move_to(RIGHT * 3.7 + UP * 0.1)
        self.play(Write(res))
        self.play(FadeOut(hl))

        # Slide the tangent and record its slope below
        axes2 = Axes(x_range=[-2.5, 2.5, 1], y_range=[-2.5, 2.5, 1], x_length=6.4, y_length=2.8, tips=False,
                     axis_config={"color": MUTED}).to_corner(DL, buff=0.4)
        self.play(FadeOut(sec), FadeOut(readout), Create(axes2))
        x = ValueTracker(-2.2)

        def tangent():
            x0 = x.get_value()
            k = df(x0)
            return VGroup(Line(axes.c2p(x0 - 0.9, f(x0) - 0.9 * k), axes.c2p(x0 + 0.9, f(x0) + 0.9 * k), color=ACCENT, stroke_width=4),
                          Dot(axes.c2p(x0, f(x0)), color=ACCENT, radius=0.09),
                          DashedLine(axes.c2p(x0, f(x0)), axes2.c2p(x0, df(x0)), color=MUTED, stroke_width=1.5),
                          Dot(axes2.c2p(x0, df(x0)), color=SECONDARY, radius=0.09))

        tan = always_redraw(tangent)
        trace = always_redraw(lambda: axes2.plot(df, x_range=[-2.2, max(x.get_value(), -2.19)], color=SECONDARY, stroke_width=5))
        dlab = MathTex(r"f'(x) = x", color=SECONDARY, font_size=36).next_to(axes2, RIGHT, buff=0.4)
        self.play(FadeIn(tan))
        self.add(trace)
        self.play(x.animate.set_value(2.2), run_time=4, rate_func=linear)
        self.play(Write(dlab))
        self.wait(1.5)
