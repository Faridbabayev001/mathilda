from manim import *

from shared.style import *

g = lambda n: (1 + 1 / n) ** n


def fmt(v: float, d: int = 4) -> str:
    """A decimal with a comma: 2{,}7183."""
    return f"{v:.{d}f}".replace(".", "{,}")


class CompoundSteps(Scene):
    """(1 + 1/n)ⁿ: splitting the interest into more and more steps; the amount grows but never passes e."""

    def construct(self):
        axes = Axes(x_range=[0, 13, 1], y_range=[1.8, 2.85, 0.2], x_length=7.6, y_length=5.4, tips=False,
                    axis_config={"color": MUTED},
                    x_axis_config={"include_numbers": True, "font_size": 24, "numbers_to_exclude": [0]},
                    y_axis_config={"include_numbers": True, "font_size": 24, "decimal_number_config": {"num_decimal_places": 1}})
        axes.to_edge(LEFT, buff=0.6).shift(DOWN * 0.2)
        formula = MathTex(r"\left(1 + \frac{1}{n}\right)^n", font_size=TITLE_SIZE - 4).move_to(RIGHT * 4.0 + UP * 2.6)
        self.play(Create(axes), Write(formula))

        e_line = DashedLine(axes.c2p(0, np.e), axes.c2p(13, np.e), color=ACCENT, stroke_width=3)
        e_lab = MathTex("e", color=ACCENT, font_size=44).next_to(e_line, RIGHT, buff=0.15)

        dots = VGroup()
        rows = VGroup()
        for n in range(1, 13):
            d = Dot(axes.c2p(n, g(n)), color=PRIMARY, radius=0.08)
            dots.add(d)
        self.play(LaggedStart(*[FadeIn(d, scale=0.4) for d in dots], lag_ratio=0.2), run_time=3)
        self.play(Create(e_line), Write(e_lab))

        table = [(1, 2.0), (2, 2.25), (12, g(12)), (365, g(365)), (10 ** 6, g(10 ** 6))]
        for n, v in table:
            n_tex = r"10^6" if n == 10 ** 6 else str(n)
            rows.add(MathTex(rf"n = {n_tex}:", rf"\;{fmt(v)}", font_size=36))
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(RIGHT * 4.0 + DOWN * 0.4)
        for r in rows:
            r[1].set_color(PRIMARY)
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
        res = MathTex(r"e = 2{,}71828\ldots", color=ACCENT, font_size=BODY_SIZE + 6).next_to(rows, DOWN, buff=0.5)
        self.play(Write(res))
        self.play(Circumscribe(res, color=ACCENT))
        self.wait(2)
