from manim import *

from shared.style import *

GAP = 0.7


def dot_grid(rows, cols, color=PRIMARY):
    return VGroup(*[
        Dot(radius=0.16, color=color).move_to(RIGHT * c * GAP + DOWN * r * GAP)
        for r in range(rows) for c in range(cols)
    ])


class ArrayRotation(Scene):
    """3 rows of 4 is 12; turned on its side, 4 rows of 3 is still 12."""

    def construct(self):
        dots = dot_grid(3, 4).move_to(LEFT * 2.5)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.06))

        rows_brace = Brace(dots, LEFT, color=SECONDARY)
        rows_lbl = MathTex("3", color=SECONDARY).next_to(rows_brace, LEFT)
        cols_brace = Brace(dots, UP, color=ACCENT)
        cols_lbl = MathTex("4", color=ACCENT).next_to(cols_brace, UP)
        self.play(GrowFromCenter(rows_brace), Write(rows_lbl), GrowFromCenter(cols_brace), Write(cols_lbl))

        # Count row by row: 4, 8, 12
        sums = VGroup()
        for r, value in enumerate((4, 8, 12)):
            row = dots[4 * r: 4 * r + 4]
            s = MathTex(str(value), color=TEXT_COLOR, font_size=LABEL_SIZE).next_to(row, RIGHT, buff=0.5)
            self.play(row.animate.set_color(SECONDARY), FadeIn(s), run_time=0.6)
            sums.add(s)

        f1 = colored_tex("3", r"\cdot", "4", "=", "12", colors={0: SECONDARY, 2: ACCENT}, size=TITLE_SIZE)
        f1.move_to(RIGHT * 3.6 + UP * 1.2)
        self.play(Write(f1))
        self.wait(0.8)

        # Turn the array a quarter turn
        self.play(FadeOut(VGroup(rows_brace, rows_lbl, cols_brace, cols_lbl, sums)), dots.animate.set_color(PRIMARY))
        self.play(Rotate(dots, -PI / 2), run_time=1.5)

        rows_brace2 = Brace(dots, LEFT, color=ACCENT)
        rows_lbl2 = MathTex("4", color=ACCENT).next_to(rows_brace2, LEFT)
        cols_brace2 = Brace(dots, UP, color=SECONDARY)
        cols_lbl2 = MathTex("3", color=SECONDARY).next_to(cols_brace2, UP)
        self.play(GrowFromCenter(rows_brace2), Write(rows_lbl2), GrowFromCenter(cols_brace2), Write(cols_lbl2))

        f2 = colored_tex("4", r"\cdot", "3", "=", "12", colors={0: ACCENT, 2: SECONDARY}, size=TITLE_SIZE)
        f2.next_to(f1, DOWN, buff=0.6)
        self.play(Write(f2))

        swap = colored_tex("3", r"\cdot", "4", "=", "4", r"\cdot", "3",
                           colors={0: SECONDARY, 2: ACCENT, 4: ACCENT, 6: SECONDARY}, size=TITLE_SIZE)
        swap.next_to(f2, DOWN, buff=0.9)
        box = SurroundingRectangle(swap, color=HIGHLIGHT, buff=0.2)
        self.play(Write(swap), Create(box))
        self.wait(2)
