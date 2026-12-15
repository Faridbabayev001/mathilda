from manim import *

from shared.style import *

CELL = 0.27


def ten_bar(color=SECONDARY):
    """A column of ten unit squares."""
    return VGroup(*[
        Square(CELL, stroke_width=1.5, color=color, fill_color=color, fill_opacity=0.45) for _ in range(10)
    ]).arrange(DOWN, buff=0)


def unit(color=ACCENT):
    return Square(CELL, stroke_width=1.5, color=color, fill_color=color, fill_opacity=0.45)


class BundleTens(Scene):
    """23 sticks are bundled into two tens and three ones."""

    def construct(self):
        sticks = VGroup(*[Line(DOWN * 0.7, UP * 0.7, stroke_width=8, color=TEXT_COLOR) for _ in range(23)])
        sticks.arrange(RIGHT, buff=0.22).move_to(UP * 0.6)
        total = MathTex("23", font_size=96, color=TEXT_COLOR).to_edge(UP, buff=0.6)

        self.play(LaggedStart(*[Create(s) for s in sticks], lag_ratio=0.08), run_time=2.5)
        self.play(Write(total))
        self.wait(0.5)

        # Bundle each ten tightly and tie it
        bundles = VGroup()
        for k in range(2):
            group = sticks[10 * k: 10 * k + 10]
            target = group.copy().arrange(RIGHT, buff=0.07).move_to(LEFT * (4.2 - 2.6 * k) + UP * 0.6)
            self.play(Transform(group, target), run_time=0.9)
            tie = Rectangle(width=group.width + 0.2, height=0.22, color=ACCENT,
                            fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(group)
            self.play(GrowFromCenter(tie), group.animate.set_color(PRIMARY), run_time=0.5)
            bundles.add(VGroup(group, tie))

        ones = sticks[20:]
        self.play(ones.animate.arrange(RIGHT, buff=0.45).move_to(RIGHT * 2.6 + UP * 0.6).set_color(SECONDARY))

        ten_labels = VGroup(*[MathTex("10", color=PRIMARY, font_size=BODY_SIZE).next_to(b, DOWN) for b in bundles])
        one_labels = VGroup(*[MathTex("1", color=SECONDARY, font_size=BODY_SIZE).next_to(s, DOWN) for s in ones])
        self.play(FadeIn(ten_labels, shift=UP * 0.2), FadeIn(one_labels, shift=UP * 0.2))
        self.wait(0.5)

        digits = MathTex("2", "3", font_size=96)
        digits[0].set_color(PRIMARY)
        digits[1].set_color(SECONDARY)
        digits.move_to(total)
        self.play(
            TransformFromCopy(bundles, digits[0]),
            TransformFromCopy(ones, digits[1]),
            FadeOut(total),
            run_time=1.2,
        )
        formula = colored_tex("23", "=", r"2 \cdot 10", "+", "3", colors={2: PRIMARY, 4: SECONDARY}, size=TITLE_SIZE)
        formula.to_edge(DOWN, buff=1.0)
        self.play(Write(formula))
        self.wait(2)


class HundredsTensOnes(Scene):
    """Ten tens make a hundred; 142 is one hundred, four tens and two ones."""

    def construct(self):
        bars = VGroup(*[ten_bar() for _ in range(10)]).arrange(RIGHT, buff=0.3).move_to(UP * 0.5)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in bars], lag_ratio=0.1))
        count = MathTex(r"10 \cdot 10 = 100", font_size=BODY_SIZE, color=TEXT_COLOR).to_edge(UP)
        self.play(Write(count))

        # The bars slide together into a 10×10 square
        self.play(bars.animate.arrange(RIGHT, buff=0).move_to(UP * 0.5), run_time=1.5)
        hundred = bars
        self.play(hundred.animate.set_color(PRIMARY).set_fill(PRIMARY, 0.45))
        self.wait(0.5)

        # 142 = one hundred, four tens, two ones
        tens = VGroup(*[ten_bar() for _ in range(4)]).arrange(RIGHT, buff=0.15)
        ones = VGroup(unit(), unit()).arrange(RIGHT, buff=0.15)
        layout = VGroup(hundred.copy(), tens, ones).arrange(RIGHT, buff=0.9, aligned_edge=DOWN).move_to(UP * 0.7)
        self.play(FadeOut(count), hundred.animate.move_to(layout[0]))
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.3) for b in tens], lag_ratio=0.15),
                  LaggedStart(*[FadeIn(u, shift=UP * 0.3) for u in ones], lag_ratio=0.15))

        digits = MathTex("1", "4", "2", font_size=96)
        for d, c in zip(digits, (PRIMARY, SECONDARY, ACCENT)):
            d.set_color(c)
        digits.to_edge(DOWN, buff=0.5).shift(LEFT * 3.6)
        self.play(
            TransformFromCopy(hundred, digits[0]),
            TransformFromCopy(tens, digits[1]),
            TransformFromCopy(ones, digits[2]),
            run_time=1.4,
        )
        formula = colored_tex("142", "=", r"1 \cdot 100", "+", r"4 \cdot 10", "+", "2",
                              colors={2: PRIMARY, 4: SECONDARY, 6: ACCENT}, size=TITLE_SIZE)
        formula.next_to(digits, RIGHT, buff=0.8)
        self.play(Write(formula))
        self.wait(2)
