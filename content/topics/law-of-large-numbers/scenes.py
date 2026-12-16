from manim import *

from shared.style import *

N = 600
rng = np.random.default_rng(11)
ROLLS = rng.integers(1, 7, N)
RUNNING = np.cumsum(ROLLS) / np.arange(1, N + 1)
SEEDS = [3, 5, 23]
OTHERS = [np.cumsum(r) / np.arange(1, N + 1) for r in (np.random.default_rng(s).integers(1, 7, N) for s in SEEDS)]


def fmt(v: float, d: int = 2) -> str:
    """A decimal with a comma: 3{,}52."""
    return f"{v:.{d}f}".replace(".", "{,}")


class RunningAverage(Scene):
    """The average of die rolls wanders at first, then flattens out at the expected value 3,5."""

    def construct(self):
        axes = Axes(x_range=[0, N, 100], y_range=[1, 6, 1], x_length=9.5, y_length=5.4, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 24}).to_edge(LEFT, buff=0.7).shift(DOWN * 0.3)
        ev = DashedLine(axes.c2p(0, 3.5), axes.c2p(N, 3.5), color=ACCENT, stroke_width=3)
        lev = MathTex(r"3{,}5", color=ACCENT, font_size=36).next_to(ev, RIGHT, buff=0.15)
        self.play(Create(axes), Create(ev), FadeIn(lev))

        n = ValueTracker(2)

        def path(series, color, width):
            k = max(int(round(n.get_value())), 2)
            return VMobject(color=color, stroke_width=width).set_points_as_corners([axes.c2p(i + 1, series[i]) for i in range(k)])

        main = always_redraw(lambda: path(RUNNING, PRIMARY, 4))
        read = always_redraw(lambda: VGroup(MathTex(rf"n = {int(round(n.get_value()))}", font_size=36),
                                            MathTex(rf"\bar x = {fmt(RUNNING[int(round(n.get_value())) - 1])}", color=PRIMARY, font_size=38))
                             .arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_corner(UR, buff=0.5))
        self.add(main, read)
        self.play(n.animate.set_value(N), run_time=7, rate_func=rate_functions.ease_in_sine)
        self.remove(main)
        self.add(path(RUNNING, PRIMARY, 4))

        # Three more experiments end up in the same place
        others = VGroup(*[VMobject(color=c, stroke_width=3, stroke_opacity=0.8).set_points_as_corners(
            [axes.c2p(i + 1, s[i]) for i in range(N)]) for s, c in zip(OTHERS, (SECONDARY, HIGHLIGHT, MUTED))])
        self.play(LaggedStart(*[Create(o) for o in others], lag_ratio=0.3), run_time=3)
        exp = MathTex(r"\frac{1+2+3+4+5+6}{6} = 3{,}5", color=ACCENT, font_size=38).to_edge(UP, buff=0.3).shift(LEFT * 1.8)
        self.play(Write(exp))
        self.wait(2)
