from manim import *

from shared.style import *

N_MAX = 30


def a(n: int) -> float:
    return 1 + (-1) ** n / n


class TermsPileUp(Scene):
    """The terms a_n = 1 + (−1)ⁿ/n crowd around 1: for any ε-band, from some N on every term stays inside it."""

    def construct(self):
        axes = Axes(x_range=[0, N_MAX + 1, 5], y_range=[0, 2, 0.5], x_length=11.5, y_length=5.2, tips=False,
                    axis_config={"color": MUTED},
                    x_axis_config={"include_numbers": True, "font_size": 26},
                    y_axis_config={"include_numbers": True, "font_size": 26, "decimal_number_config": {"num_decimal_places": 1}})
        axes.to_edge(DOWN, buff=0.5).shift(RIGHT * 0.3)
        formula = MathTex(r"a_n = 1 + \frac{(-1)^n}{n}", font_size=BODY_SIZE + 4).to_corner(UL, buff=0.4).shift(RIGHT * 0.8)
        self.play(Create(axes), Write(formula))

        dots = VGroup(*[Dot(axes.c2p(n, a(n)), radius=0.07, color=PRIMARY) for n in range(1, N_MAX + 1)])
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.08), run_time=3)
        limit = DashedLine(axes.c2p(0, 1), axes.c2p(N_MAX + 1, 1), color=ACCENT, stroke_width=3)
        lim_lab = MathTex(r"\lim_{n\to\infty} a_n = 1", color=ACCENT, font_size=BODY_SIZE + 4).to_corner(UR, buff=0.4)
        self.play(Create(limit), Write(lim_lab))

        def band(eps, color):
            rect = Polygon(axes.c2p(0, 1 - eps), axes.c2p(N_MAX + 1, 1 - eps), axes.c2p(N_MAX + 1, 1 + eps), axes.c2p(0, 1 + eps),
                           stroke_width=0, fill_color=color, fill_opacity=0.18)
            brace = Brace(Line(axes.c2p(N_MAX + 1, 1), axes.c2p(N_MAX + 1, 1 + eps)), RIGHT, buff=0.05, color=color)
            lab = MathTex(r"\varepsilon", color=color, font_size=34).next_to(brace, RIGHT, buff=0.05)
            return VGroup(rect, brace, lab)

        for eps, color in ((0.25, SECONDARY), (0.08, HIGHLIGHT)):
            n0 = int(np.floor(1 / eps)) + 1  # |a_n − 1| = 1/n < ε for n ≥ n0
            b = band(eps, color)
            mark = DashedLine(axes.c2p(n0, 0), axes.c2p(n0, 2), color=color, stroke_width=2)
            nlab = MathTex("N", "=", str(n0), color=color, font_size=34).next_to(axes.c2p(n0, 2), UP, buff=0.1)
            self.play(FadeIn(b))
            self.play(Create(mark), Write(nlab))
            self.play(*[d.animate.set_color(color) for n, d in zip(range(1, N_MAX + 1), dots) if n >= n0],
                      *[d.animate.set_color(MUTED) for n, d in zip(range(1, N_MAX + 1), dots) if n < n0], run_time=1)
            self.wait(1)
            if color == SECONDARY:
                self.play(FadeOut(b), FadeOut(mark), FadeOut(nlab))
        self.wait(1.5)
