from manim import *

from shared.style import *

N = 400
rng = np.random.default_rng(7)
FLIPS = rng.integers(0, 2, N)          # 1 = heads
RUNNING = np.cumsum(FLIPS) / np.arange(1, N + 1)


def fmt(v: float, d: int = 3) -> str:
    """A decimal with a comma: 0{,}512."""
    return f"{v:.{d}f}".replace(".", "{,}")


class CoinFlips(Scene):
    """The share of heads jumps around at first, then settles towards 1/2."""

    def construct(self):
        axes = Axes(x_range=[0, N, 100], y_range=[0, 1, 0.25], x_length=9, y_length=5, tips=False,
                    axis_config={"color": MUTED},
                    x_axis_config={"include_numbers": True, "font_size": 24},
                    y_axis_config={"include_numbers": True, "font_size": 24, "decimal_number_config": {"num_decimal_places": 2}})
        axes.to_edge(LEFT, buff=0.7).shift(DOWN * 0.3)
        half = DashedLine(axes.c2p(0, 0.5), axes.c2p(N, 0.5), color=ACCENT, stroke_width=3)
        lh = MathTex(r"\tfrac12", color=ACCENT, font_size=40).next_to(half, RIGHT, buff=0.15)
        self.play(Create(axes), Create(half), FadeIn(lh))

        # The first flips one by one as coins
        coins = VGroup()
        for k in range(10):
            c = Circle(radius=0.22, stroke_width=3, color=ACCENT if FLIPS[k] else MUTED,
                       fill_color=ACCENT if FLIPS[k] else BG_COLOR, fill_opacity=0.9 if FLIPS[k] else 0)
            coins.add(c)
        coins.arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35).shift(LEFT * 1.6)
        self.play(LaggedStart(*[FadeIn(c, scale=0.3) for c in coins], lag_ratio=0.25), run_time=2)

        n = ValueTracker(1)

        def curve():
            k = int(round(n.get_value()))
            pts = [axes.c2p(i + 1, RUNNING[i]) for i in range(k)]
            if len(pts) < 2:
                return Dot(pts[0], color=PRIMARY, radius=0.05)
            return VMobject(color=PRIMARY, stroke_width=4).set_points_as_corners(pts)

        def readout():
            k = int(round(n.get_value()))
            heads = int(FLIPS[:k].sum())
            return VGroup(MathTex(rf"n = {k}", font_size=38),
                          MathTex(rf"\frac{{{heads}}}{{{k}}} \approx {fmt(heads / k)}", color=PRIMARY, font_size=40)
                          ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5).shift(UP * 0.5)

        path = always_redraw(curve)
        nums = always_redraw(readout)
        self.add(path, nums)
        self.play(n.animate.set_value(10), run_time=2, rate_func=linear)
        self.play(FadeOut(coins))
        self.play(n.animate.set_value(N), run_time=7, rate_func=rate_functions.ease_in_sine)
        res = MathTex(r"P = \tfrac12", color=ACCENT, font_size=TITLE_SIZE - 6).next_to(nums, DOWN, buff=0.7).align_to(nums, LEFT)
        self.play(Write(res))
        self.wait(2)
