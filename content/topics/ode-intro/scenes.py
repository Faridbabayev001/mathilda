from manim import *

from shared.style import *


def solution(c):
    return lambda x: x - 1 + c * np.exp(-x)


def visible_range(f, lo=-3.0, hi=3.0, ymax=3.0):
    """The last stretch of [lo, hi] on which |f| stays inside the axes."""
    xs = np.linspace(lo, hi, 601)
    ok = np.abs(f(xs)) <= ymax
    start = hi
    for x, good in zip(xs[::-1], ok[::-1]):
        if not good:
            break
        start = x
    return start, hi


class SlopeField(Scene):
    """y' = x - y: a short slope at every point; solution curves follow the slopes, one of them a straight line."""

    def construct(self):
        axes = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=6.6, y_length=6.6,
                    axis_config={"stroke_color": MUTED, "stroke_width": 2, "include_tip": False}).shift(LEFT * 2.8)
        eq = MathTex("y'", "=", "x - y", font_size=56).move_to(RIGHT * 3.9 + UP * 2.6)
        eq[0].set_color(ACCENT)
        self.play(Create(axes), Write(eq))

        segs = VGroup()
        L = 0.17
        for x in np.arange(-2.75, 3.0, 0.5):
            for y in np.arange(-2.75, 3.0, 0.5):
                m = x - y
                d = np.array([1, m]) / np.hypot(1, m)
                p = axes.c2p(x, y)
                v = (axes.c2p(x + d[0], y + d[1]) - axes.c2p(x, y))
                v = v / np.linalg.norm(v) * L
                segs.add(Line(p - v, p + v, color=PRIMARY, stroke_width=3, stroke_opacity=0.75))
        self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.004), run_time=2.5)

        # a point and its slope
        sample = VGroup()
        for (x, y) in [(2, 0), (0, 2), (1, 1)]:
            d = Dot(axes.c2p(x, y), color=ACCENT, radius=0.08)
            t = MathTex(f"{x - y}", font_size=30, color=ACCENT).next_to(d, UR, buff=0.05)
            sample.add(d, t)
        calc = MathTex(r"(2,\ 0):\ y' = 2", font_size=36, color=ACCENT).next_to(eq, DOWN, buff=0.5)
        self.play(FadeIn(sample), Write(calc))
        self.wait(0.8)
        self.play(FadeOut(sample), FadeOut(calc))

        # solution curves
        curves = VGroup()
        for c in (-3, -1.5, -0.5, 0.5, 1.5, 3, 6):
            f = solution(c)
            curves.add(axes.plot(f, x_range=[*visible_range(f), 0.01], color=SECONDARY, stroke_width=4))
        self.play(LaggedStart(*[Create(cv) for cv in curves], lag_ratio=0.2), run_time=3)
        sol = MathTex(r"y = x - 1 + Ce^{-x}", font_size=44, color=SECONDARY).next_to(eq, DOWN, buff=0.5)
        self.play(Write(sol))

        line = axes.plot(solution(0), x_range=[-2, 3], color=ACCENT, stroke_width=6)
        lt = MathTex(r"C = 0:\ y = x - 1", font_size=40, color=ACCENT).next_to(sol, DOWN, buff=0.45)
        self.play(Create(line), Write(lt))

        # one solution through (0, 1): C = 2
        f = solution(2)
        one = axes.plot(f, x_range=[*visible_range(f), 0.01], color=HIGHLIGHT, stroke_width=6)
        start = Dot(axes.c2p(0, 1), color=HIGHLIGHT, radius=0.1)
        ic = MathTex(r"y(0) = 1 \Rightarrow C = 2", font_size=40, color=HIGHLIGHT).next_to(lt, DOWN, buff=0.45)
        self.play(FadeIn(start, scale=2), Write(ic))
        mover = Dot(axes.c2p(0, 1), color=HIGHLIGHT, radius=0.1)
        self.play(Create(one), MoveAlongPath(mover, one), run_time=2)
        self.wait(1.2)
