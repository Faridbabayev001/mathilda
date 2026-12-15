from manim import *

from shared.style import *

BOX = 1.1


def box(color=PRIMARY):
    sq = Square(BOX, color=color, stroke_width=4, fill_color=color, fill_opacity=0.15)
    x = MathTex("x", color=color, font_size=48).move_to(sq)
    return VGroup(sq, x)


def dots_in(sq, n, color):
    """n dots arranged inside a box."""
    cols = 2 if n <= 4 else 3
    g = VGroup(*[Dot(radius=0.09, color=color) for _ in range(n)]).arrange_in_grid(cols=cols, buff=0.16)
    return g.move_to(sq)


class BoxWithUnknown(Scene):
    """2x + 3: two boxes and three dots; with x = 4 it is 11, with x = 5 it is 13."""

    def construct(self):
        boxes = VGroup(box(), box()).arrange(RIGHT, buff=0.4)
        plus = MathTex("+", font_size=60, color=TEXT_COLOR)
        units = VGroup(*[Dot(radius=0.13, color=ACCENT) for _ in range(3)]).arrange(RIGHT, buff=0.3)
        row = VGroup(boxes, plus, units).arrange(RIGHT, buff=0.6).move_to(UP * 0.4)
        expr = colored_tex("2x", "+", "3", colors={0: PRIMARY, 2: ACCENT}, size=72).move_to(UP * 2.4)

        self.play(LaggedStart(*[FadeIn(b, scale=0.7) for b in boxes], lag_ratio=0.3))
        self.play(Write(plus), LaggedStart(*[GrowFromCenter(u) for u in units], lag_ratio=0.2))
        self.play(TransformFromCopy(VGroup(boxes, plus, units), expr), run_time=1.2)
        self.wait(0.5)

        for value, result, color in ((4, 11, SECONDARY), (5, 13, HIGHLIGHT)):
            fills = VGroup(*[dots_in(b[0], value, color) for b in boxes])
            sub = MathTex(rf"x = {value}", color=color, font_size=48).next_to(row, DOWN, buff=1.2).shift(LEFT * 3)
            self.play(Write(sub), *[b[1].animate.set_opacity(0.15) for b in boxes])
            self.play(LaggedStart(*[FadeIn(f, lag_ratio=0.1) for f in fills], lag_ratio=0.3))
            calc = MathTex(rf"2 \cdot {value} + 3 = {result}", font_size=56, color=TEXT_COLOR).next_to(sub, RIGHT, buff=1.0)
            calc[0][2].set_color(color)
            self.play(Write(calc))
            self.wait(1)
            if value == 4:
                self.play(FadeOut(fills), FadeOut(sub), FadeOut(calc), *[b[1].animate.set_opacity(1) for b in boxes])
        self.wait(1.5)
