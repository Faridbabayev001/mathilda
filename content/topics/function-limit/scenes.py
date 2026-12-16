from manim import *

from shared.style import *


def fmt(v: float, d: int = 3) -> str:
    """A decimal with a comma: 1{,}999."""
    return f"{v:.{d}f}".replace(".", "{,}")


class ApproachFromBothSides(Scene):
    """f(x) = (x² − 1)/(x − 1) has a hole at x = 1, yet f(x) → 2 as x → 1 from either side."""

    def construct(self):
        axes = Axes(x_range=[-0.5, 3, 1], y_range=[-0.5, 4, 1], x_length=7, y_length=6.2, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 28}).to_edge(LEFT, buff=0.6)
        f = lambda x: x + 1
        graph = axes.plot(f, x_range=[-0.5, 2.9], color=PRIMARY, stroke_width=5)
        hole = Circle(radius=0.1, color=PRIMARY, stroke_width=4).set_fill(BG_COLOR, 1).move_to(axes.c2p(1, 2))
        formula = MathTex(r"f(x) = \frac{x^2 - 1}{x - 1}", font_size=BODY_SIZE + 6).move_to(RIGHT * 3.8 + UP * 2.6)
        self.play(Create(axes), Write(formula))
        self.play(Create(graph), FadeIn(hole))
        undefined = MathTex(r"f(1) = \frac{0}{0}", color=HIGHLIGHT, font_size=BODY_SIZE).next_to(formula, DOWN, buff=0.4)
        self.play(Write(undefined))

        t = ValueTracker(1.0)  # distance from 1
        L = lambda: 1 - t.get_value()
        R = lambda: 1 + t.get_value()

        def marks():
            g = VGroup()
            for x, c in ((L(), SECONDARY), (R(), ACCENT)):
                g.add(Dot(axes.c2p(x, 0), color=c, radius=0.09), Dot(axes.c2p(x, f(x)), color=c, radius=0.1),
                      DashedLine(axes.c2p(x, 0), axes.c2p(x, f(x)), color=c, stroke_width=2),
                      DashedLine(axes.c2p(x, f(x)), axes.c2p(0, f(x)), color=c, stroke_width=2),
                      Dot(axes.c2p(0, f(x)), color=c, radius=0.09))
            return g

        def table():
            rows = VGroup(MathTex(rf"x = {fmt(L())}", r"\;\Rightarrow\;", rf"f(x) = {fmt(f(L()))}", color=SECONDARY, font_size=36),
                          MathTex(rf"x = {fmt(R())}", r"\;\Rightarrow\;", rf"f(x) = {fmt(f(R()))}", color=ACCENT, font_size=36))
            return rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.8 + DOWN * 0.2)

        m = always_redraw(marks)
        tb = always_redraw(table)
        self.play(FadeIn(m), FadeIn(tb))
        for v in (0.5, 0.1, 0.01, 0.001):
            self.play(t.animate.set_value(v), run_time=1.6, rate_func=smooth)
            self.wait(0.4)

        res = MathTex(r"\lim_{x \to 1} f(x) = 2", color=TEXT_COLOR, font_size=BODY_SIZE + 8).move_to(RIGHT * 3.8 + DOWN * 2.4)
        self.play(Write(res), Flash(axes.c2p(1, 2), color=ACCENT))
        self.wait(2)
