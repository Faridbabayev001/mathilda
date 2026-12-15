from manim import *

from shared.style import *

S = 0.36


def batch(color_a=SECONDARY, color_b=ACCENT):
    """One batch of the recipe: 2 green and 3 yellow squares."""
    a = VGroup(*[Square(S, color=color_a, fill_color=color_a, fill_opacity=0.8) for _ in range(2)]).arrange(RIGHT, buff=0.08)
    b = VGroup(*[Square(S, color=color_b, fill_color=color_b, fill_opacity=0.8) for _ in range(3)]).arrange(RIGHT, buff=0.08)
    return VGroup(a, b)


class ScaleTogether(Scene):
    """2 : 3 = 4 : 6 = 6 : 9; the pairs lie on one line through the origin."""

    def construct(self):
        axes = Axes(x_range=[0, 7, 1], y_range=[0, 10, 1], x_length=4.6, y_length=5.6, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 24}).to_edge(RIGHT, buff=0.8)
        self.play(Create(axes))

        rows = VGroup()
        ratios = [("2", "3"), ("4", "6"), ("6", "9")]
        for k in range(1, 4):
            greens = VGroup(*[Square(S, color=SECONDARY, fill_color=SECONDARY, fill_opacity=0.8) for _ in range(2 * k)]).arrange(RIGHT, buff=0.08)
            yellows = VGroup(*[Square(S, color=ACCENT, fill_color=ACCENT, fill_opacity=0.8) for _ in range(3 * k)]).arrange(RIGHT, buff=0.08)
            pair = VGroup(greens, yellows).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            rows.add(pair)
        rows.arrange(DOWN, buff=0.55, aligned_edge=LEFT).to_edge(LEFT, buff=0.8).shift(UP * 0.4)

        labels = VGroup()
        dots = VGroup()
        for k, (pair, (a, b)) in enumerate(zip(rows, ratios), start=1):
            self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in pair[0]], lag_ratio=0.05),
                      LaggedStart(*[FadeIn(s, scale=0.5) for s in pair[1]], lag_ratio=0.05), run_time=0.9)
            lbl = colored_tex(a, ":", b, colors={0: SECONDARY, 2: ACCENT}).next_to(pair, RIGHT, buff=0.4)
            lbl.set_x(-1.0)
            dot = Dot(axes.c2p(2 * k, 3 * k), radius=0.1, color=PRIMARY)
            self.play(Write(lbl), FadeIn(dot, scale=2))
            labels.add(lbl)
            dots.add(dot)

        line = axes.plot(lambda x: 1.5 * x, x_range=[0, 6.6], color=PRIMARY)
        self.play(Create(line), run_time=1.2)

        eq = colored_tex(r"\frac{2}{3}", "=", r"\frac{4}{6}", "=", r"\frac{6}{9}", colors={0: PRIMARY, 2: PRIMARY, 4: PRIMARY},
                         size=TITLE_SIZE).to_corner(DL, buff=0.5)
        self.play(Write(eq))
        self.wait(2)
