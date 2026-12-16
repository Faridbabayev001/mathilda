from manim import *

from shared.style import *

S = 0.72  # cell size


class TwoDiceGrid(Scene):
    """All 36 outcomes of two dice; the cells with sum 7 are 6 of them, so P = 6/36 = 1/6."""

    def construct(self):
        origin = np.array([-6.2, -3.2, 0])
        cells = VGroup()
        for i in range(6):
            for j in range(6):
                sq = Square(S, stroke_color=MUTED, stroke_width=2, fill_color=PRIMARY, fill_opacity=0.15)
                sq.move_to(origin + np.array([(i + 0.5) * S + 0.6, (j + 0.5) * S + 0.6, 0]))
                cells.add(sq)
        cell = lambda a, b: cells[(a - 1) * 6 + (b - 1)]
        top = VGroup(*[MathTex(str(k), color=PRIMARY, font_size=34).next_to(cell(k, 1), DOWN, buff=0.15) for k in range(1, 7)])
        side = VGroup(*[MathTex(str(k), color=SECONDARY, font_size=34).next_to(cell(1, k), LEFT, buff=0.15) for k in range(1, 7)])
        self.play(FadeIn(top), FadeIn(side))
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.02), run_time=1.5)
        sums = VGroup(*[MathTex(str(a + b), font_size=26, color=TEXT_COLOR).move_to(cell(a, b)) for a in range(1, 7) for b in range(1, 7)])
        self.play(FadeIn(sums, lag_ratio=0.02), run_time=1.5)
        total = MathTex(r"6 \cdot 6 = 36", font_size=BODY_SIZE + 4).move_to(RIGHT * 3.6 + UP * 2.6)
        self.play(Write(total))

        for target, color, frac in ((7, ACCENT, r"P(7) = \frac{6}{36} = \frac16"), (10, HIGHLIGHT, r"P(10) = \frac{3}{36} = \frac{1}{12}")):
            hits = [cell(a, b) for a in range(1, 7) for b in range(1, 7) if a + b == target]
            self.play(*[c.animate.set_fill(color, 0.85) for c in hits], run_time=1)
            lab = MathTex(frac, color=color, font_size=BODY_SIZE + 4)
            lab.move_to(RIGHT * 3.6 + (UP * 0.8 if target == 7 else DOWN * 1.2))
            self.play(Write(lab))
            self.wait(0.8)

        rule = MathTex(r"P(A) = \frac{m}{n}", font_size=BODY_SIZE + 6).move_to(RIGHT * 3.6 + DOWN * 3.0)
        self.play(Write(rule))
        self.wait(2)
