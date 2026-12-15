from manim import *

from shared.style import *

SIDE = 4.2


class OverlapStrips(Scene):
    """2/3 · 3/4 as the overlap of two strips in a unit square: 6/12 = 1/2."""

    def construct(self):
        origin = LEFT * 5.6 + DOWN * 2.1  # bottom-left corner of the unit square
        square = Square(SIDE, color=TEXT_COLOR, stroke_width=3).move_to(origin + (RIGHT + UP) * SIDE / 2)
        self.play(Create(square))

        # Columns: thirds, two shaded
        cols = VGroup(*[Rectangle(width=SIDE / 3, height=SIDE, stroke_width=2, color=TEXT_COLOR,
                                  fill_color=SECONDARY, fill_opacity=0.45 if i < 2 else 0)
                        .move_to(origin + RIGHT * SIDE / 3 * (i + 0.5) + UP * SIDE / 2) for i in range(3)])
        lc = MathTex(r"\frac{2}{3}", color=SECONDARY, font_size=48).next_to(square, DOWN, buff=0.2)
        self.play(FadeIn(cols), Write(lc))

        # Rows: quarters, three shaded
        rows = VGroup(*[Rectangle(width=SIDE, height=SIDE / 4, stroke_width=2, color=TEXT_COLOR,
                                  fill_color=ACCENT, fill_opacity=0.35 if i < 3 else 0)
                        .move_to(origin + UP * SIDE / 4 * (i + 0.5) + RIGHT * SIDE / 2) for i in range(4)])
        lr = MathTex(r"\frac{3}{4}", color=ACCENT, font_size=48).next_to(square, LEFT, buff=0.2)
        self.play(FadeIn(rows), Write(lr))
        self.wait(0.5)

        # The overlap: 2 × 3 = 6 of the 3 × 4 = 12 small cells
        cells = VGroup(*[Rectangle(width=SIDE / 3, height=SIDE / 4, stroke_width=2, color=TEXT_COLOR,
                                   fill_color=HIGHLIGHT, fill_opacity=0.85)
                         .move_to(origin + RIGHT * SIDE / 3 * (c + 0.5) + UP * SIDE / 4 * (r + 0.5))
                         for r in range(3) for c in range(2)])
        self.play(FadeOut(cols), FadeOut(rows), LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.12))
        grid = VGroup(*[Line(origin + RIGHT * SIDE / 3 * i, origin + RIGHT * SIDE / 3 * i + UP * SIDE, color=MUTED) for i in (1, 2)],
                      *[Line(origin + UP * SIDE / 4 * i, origin + UP * SIDE / 4 * i + RIGHT * SIDE, color=MUTED) for i in (1, 2, 3)])
        self.play(Create(grid))

        f = MathTex(r"\frac{2}{3}", r"\cdot", r"\frac{3}{4}", "=", r"\frac{2 \cdot 3}{3 \cdot 4}", "=", r"\frac{6}{12}", "=", r"\frac{1}{2}",
                    font_size=BODY_SIZE + 4, color=TEXT_COLOR)
        f[0].set_color(SECONDARY)
        f[2].set_color(ACCENT)
        f[6].set_color(HIGHLIGHT)
        f[8].set_color(HIGHLIGHT)
        f.move_to(RIGHT * 2.6 + UP * 0.8)
        self.play(Write(f[:5]))
        self.play(Write(f[5:7]))
        self.play(Write(f[7:]))

        # 6 of 12 is half the square: move the top two cells into the empty corner
        top = [cells[4], cells[5]]  # row 2, columns 0 and 1
        spots = [origin + RIGHT * SIDE / 3 * 2.5 + UP * SIDE / 4 * (r + 0.5) for r in (0, 1)]
        self.play(*[c.animate.move_to(p) for c, p in zip(top, spots)], run_time=1.5)
        half = Rectangle(width=SIDE, height=SIDE / 2, color=HIGHLIGHT, stroke_width=6).move_to(origin + RIGHT * SIDE / 2 + UP * SIDE / 4)
        self.play(Create(half))
        self.wait(2)
