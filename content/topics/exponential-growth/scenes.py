from manim import *

from shared.style import *

K = np.log(2) / 2  # doubling (or halving) every 2 units of time


def fmt(v, d=2):
    s = f"{v:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace(".", "{,}")


class RateProportional(Scene):
    """y' = ky: the tangent's slope is always 0,35 times the height, so y doubles every 2 steps; with -k it halves."""

    def construct(self):
        axes = Axes(x_range=[0, 6.5, 1], y_range=[0, 8.5, 1], x_length=7, y_length=6.2,
                    axis_config={"stroke_color": MUTED, "stroke_width": 2, "include_tip": False},
                    ).shift(LEFT * 2.8 + DOWN * 0.1)
        axes.add_coordinates(font_size=24)
        eq = MathTex("y'", "=", "k", "y", font_size=56).move_to(RIGHT * 4.0 + UP * 3.0)
        eq[0].set_color(ACCENT)
        eq[3].set_color(PRIMARY)
        self.play(Create(axes), Write(eq))

        grow = lambda t: np.exp(K * t)
        curve = axes.plot(grow, x_range=[0, 6], color=PRIMARY, stroke_width=5)
        t = ValueTracker(0)

        def tangent():
            x = t.get_value()
            y, m = grow(x), K * grow(x)
            return Line(axes.c2p(x - 0.6, y - 0.6 * m), axes.c2p(x + 0.6, y + 0.6 * m), color=ACCENT, stroke_width=4)

        tan = always_redraw(tangent)
        dot = always_redraw(lambda: Dot(axes.c2p(t.get_value(), grow(t.get_value())), color=ACCENT, radius=0.09))
        h = always_redraw(lambda: DashedLine(axes.c2p(t.get_value(), 0), axes.c2p(t.get_value(), grow(t.get_value())),
                                             color=PRIMARY, stroke_width=3))
        live = always_redraw(lambda: VGroup(
            MathTex(r"y = " + fmt(grow(t.get_value())), font_size=38, color=PRIMARY),
            MathTex(r"y' = " + fmt(K * grow(t.get_value())), font_size=38, color=ACCENT),
            MathTex(r"\frac{y'}{y} = " + fmt(K), font_size=38),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 4.0 + UP * 1.0))
        self.add(h, tan, dot, live)
        self.play(Create(curve), t.animate.set_value(6), run_time=5, rate_func=linear)

        marks = VGroup()
        for x in (0, 2, 4, 6):
            marks.add(Dot(axes.c2p(x, grow(x)), color=PRIMARY, radius=0.08))
        double = MathTex(r"1 \to 2 \to 4 \to 8", font_size=40, color=PRIMARY).move_to(RIGHT * 4.0 + DOWN * 0.9)
        self.play(FadeOut(tan), FadeOut(dot), FadeOut(h), FadeOut(live), FadeIn(marks), Write(double))
        sol = MathTex(r"y = y_0\, e^{kt}", font_size=46).next_to(eq, DOWN, buff=0.35)
        self.play(Write(sol))
        self.wait(0.5)

        # decay: k < 0
        decay = lambda x: 8 * np.exp(-K * x)
        dcurve = axes.plot(decay, x_range=[0, 6], color=HIGHLIGHT, stroke_width=5)
        steps = VGroup()
        for a in (0, 2, 4):
            ya, yb = decay(a), decay(a + 2)
            steps.add(DashedLine(axes.c2p(a, ya), axes.c2p(a + 2, ya), color=HIGHLIGHT, stroke_width=2),
                      DashedLine(axes.c2p(a + 2, ya), axes.c2p(a + 2, yb), color=HIGHLIGHT, stroke_width=2))
        half = MathTex(r"8 \to 4 \to 2 \to 1", font_size=40, color=HIGHLIGHT).next_to(double, DOWN, buff=0.4)
        kneg = MathTex(r"k < 0", font_size=40, color=HIGHLIGHT).next_to(half, DOWN, buff=0.4)
        self.play(Create(dcurve), run_time=2)
        self.play(Create(steps), Write(half), Write(kneg), run_time=2)
        self.wait(1.5)
