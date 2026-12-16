from manim import *

from shared.style import *

TIGHT = [4, 5, 5, 6]    # mean 5, variance 0,5
WIDE = [1, 3, 7, 9]     # mean 5, variance 10
U = 0.75                # scene units per unit


def fmt(v: float, d: int = 2) -> str:
    """A decimal with a comma: 3{,}16."""
    return f"{v:.{d}f}".replace(".", "{,}")


class SpreadAroundMean(Scene):
    """Two data sets with the same mean: squares on the deviations show the variance, their mean area."""

    def construct(self):
        line = NumberLine(x_range=[0, 10, 1], length=10 * U, include_numbers=True, font_size=26, color=MUTED)
        line.to_edge(LEFT, buff=0.6).shift(DOWN * 2.6)
        mean = DashedLine(line.n2p(5), line.n2p(5) + UP * 5.6, color=ACCENT, stroke_width=3)
        lm = MathTex(r"\bar x = 5", color=ACCENT, font_size=36).next_to(mean, UP, buff=0.1)
        self.play(Create(line), Create(mean), Write(lm))

        def picture(data, color):
            dots, squares = VGroup(), VGroup()
            used = {}
            for v in data:
                h = used.get(v, 0)
                used[v] = h + 1
                d = abs(v - 5) * U
                base = line.n2p(v) + UP * (0.25 + h * 0.35)
                dots.add(Dot(base, color=color, radius=0.12))
                if d > 0:
                    sq = Square(d, stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.3)
                    sq.move_to(line.n2p((v + 5) / 2) + UP * (d / 2 + 0.05))
                    squares.add(sq)
            return dots, squares

        def var(data):
            m = sum(data) / len(data)
            return sum((x - m) ** 2 for x in data) / len(data)

        formula = MathTex(r"\sigma^2 = \frac{1}{n}\sum (x_i - \bar x)^2", font_size=BODY_SIZE + 2).to_corner(UR, buff=0.5)
        self.play(Write(formula))
        readouts = VGroup()
        for data, color in ((TIGHT, SECONDARY), (WIDE, HIGHLIGHT)):
            dots, squares = picture(data, color)
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.4) for d in dots], lag_ratio=0.15))
            devs = VGroup(*[Line(line.n2p(5) + UP * 0.05, line.n2p(v) + UP * 0.05, color=color, stroke_width=6) for v in data if v != 5])
            self.play(Create(devs))
            self.play(*[GrowFromEdge(s, DOWN) for s in squares], run_time=1.2)
            v = var(data)
            r = MathTex(rf"\sigma^2 = {fmt(v, 1)}", r"\quad", rf"\sigma \approx {fmt(np.sqrt(v))}", color=color, font_size=40)
            readouts.add(r)
            readouts.arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(formula, DOWN, buff=0.6).align_to(formula, LEFT)
            self.play(Write(r))
            self.wait(0.8)
            if color == SECONDARY:
                self.play(FadeOut(dots), FadeOut(devs), FadeOut(squares))
        self.wait(2)
