from manim import *

from shared.style import *

CELL = 0.5


class HundredGrid(Scene):
    """A 10×10 grid: 25 cells are 25% (a quarter), one column is 10%."""

    def construct(self):
        origin = LEFT * 5.5 + UP * 2.5  # top-left corner
        cells = VGroup(*[Square(CELL, stroke_width=1.5, color=MUTED, fill_opacity=0)
                         .move_to(origin + RIGHT * CELL * (c + 0.5) + DOWN * CELL * (r + 0.5))
                         for r in range(10) for c in range(10)])
        self.play(Create(cells, lag_ratio=0.01), run_time=1.5)
        hundred = MathTex("100", color=TEXT_COLOR, font_size=TITLE_SIZE).move_to(RIGHT * 3 + UP * 2.4)
        self.play(Write(hundred))

        def cell(r, c):
            return cells[10 * r + c]

        # A quarter: the 5×5 block
        quarter = VGroup(*[cell(r, c) for r in range(5) for c in range(5)])
        self.play(LaggedStart(*[q.animate.set_fill(SECONDARY, 0.75) for q in quarter], lag_ratio=0.03), run_time=1.6)
        f1 = MathTex(r"\frac{25}{100}", "=", r"\frac{1}{4}", "=", r"25\%", font_size=TITLE_SIZE, color=SECONDARY)
        f1[1].set_color(TEXT_COLOR)
        f1[3].set_color(TEXT_COLOR)
        f1.move_to(RIGHT * 3.2 + UP * 0.8)
        self.play(FadeOut(hundred), Write(f1))
        self.wait(0.8)

        # One column: 10%
        column = VGroup(*[cell(r, 9) for r in range(10)])
        self.play(LaggedStart(*[q.animate.set_fill(ACCENT, 0.75) for q in column], lag_ratio=0.05))
        f2 = MathTex(r"\frac{10}{100}", "=", r"\frac{1}{10}", "=", r"10\%", font_size=TITLE_SIZE, color=ACCENT)
        f2[1].set_color(TEXT_COLOR)
        f2[3].set_color(TEXT_COLOR)
        f2.next_to(f1, DOWN, buff=0.6)
        self.play(Write(f2))

        rule = MathTex(r"p\%", "=", r"\frac{p}{100}", font_size=TITLE_SIZE, color=PRIMARY)
        rule[1].set_color(TEXT_COLOR)
        rule.next_to(f2, DOWN, buff=0.7)
        box = SurroundingRectangle(rule, color=PRIMARY, buff=0.2)
        self.play(Write(rule), Create(box))
        self.wait(2)
