from manim import *

from shared.style import *


def xbox():
    sq = Square(0.9, color=PRIMARY, stroke_width=3, fill_color=PRIMARY, fill_opacity=0.25)
    return VGroup(sq, MathTex("x", color=PRIMARY, font_size=42).move_to(sq))


def unit():
    return Square(0.45, color=ACCENT, fill_color=ACCENT, fill_opacity=0.85, stroke_width=1)


class BalanceScale(Scene):
    """2x + 3 = 9 on a balance: take 3 from both sides, then halve both sides: x = 3."""

    def construct(self):
        pivot = Triangle(color=MUTED, fill_color=MUTED, fill_opacity=1).scale(0.45).move_to(DOWN * 1.8 + LEFT * 2.5)
        beam = Line(LEFT * 4.2, RIGHT * 4.2, color=TEXT_COLOR, stroke_width=6).next_to(pivot, UP, buff=0).shift(UP * 0.05)
        pan_l = Line(LEFT * 1.6, RIGHT * 1.6, color=TEXT_COLOR, stroke_width=5).move_to(beam.get_left() + RIGHT * 1.6 + UP * 0.02)
        pan_r = pan_l.copy().move_to(beam.get_right() + LEFT * 1.6 + UP * 0.02)
        self.play(FadeIn(pivot), Create(beam))

        left_x = VGroup(xbox(), xbox()).arrange(RIGHT, buff=0.15)
        left_u = VGroup(*[unit() for _ in range(3)]).arrange(UP, buff=0.05)
        left = VGroup(left_x, left_u).arrange(RIGHT, buff=0.25, aligned_edge=DOWN).next_to(pan_l, UP, buff=0.05)
        right_u = VGroup(*[unit() for _ in range(9)]).arrange_in_grid(rows=3, cols=3, buff=0.05).next_to(pan_r, UP, buff=0.05)
        self.play(FadeIn(left, shift=DOWN * 0.3), FadeIn(right_u, shift=DOWN * 0.3))

        eqs = VGroup(
            colored_tex("2x", "+", "3", "=", "9", colors={0: PRIMARY, 2: ACCENT, 4: ACCENT}, size=56),
            colored_tex("2x", "=", "6", colors={0: PRIMARY, 2: ACCENT}, size=56),
            colored_tex("x", "=", "3", colors={0: PRIMARY, 2: ACCENT}, size=56),
        ).arrange(DOWN, buff=0.55, aligned_edge=LEFT).to_edge(RIGHT, buff=0.7).shift(UP * 1.2)
        self.play(Write(eqs[0]))
        self.wait(0.5)

        # Take 3 units from both sides
        minus = MathTex("-3", color=HIGHLIGHT, font_size=40)
        m1 = minus.copy().next_to(left_u, UP)
        m2 = minus.copy().next_to(right_u, UP)
        self.play(FadeIn(m1), FadeIn(m2))
        gone_r = right_u[6:]
        self.play(FadeOut(left_u, shift=UP * 0.6), FadeOut(gone_r, shift=UP * 0.6), FadeOut(m1), FadeOut(m2))
        self.play(TransformFromCopy(eqs[0], eqs[1]))
        self.wait(0.5)

        # Split both sides into two equal halves
        rest = right_u[:6]
        self.play(left_x.animate.arrange(RIGHT, buff=0.7).next_to(pan_l, UP, buff=0.05),
                  rest.animate.arrange_in_grid(rows=3, cols=2, buff=(0.7, 0.05)).next_to(pan_r, UP, buff=0.05))
        half_l = SurroundingRectangle(left_x[0], color=SECONDARY, buff=0.08)
        half_r = SurroundingRectangle(VGroup(rest[0], rest[2], rest[4]), color=SECONDARY, buff=0.08)
        self.play(Create(half_l), Create(half_r))
        self.play(TransformFromCopy(eqs[1], eqs[2]))
        self.play(Circumscribe(eqs[2], color=SECONDARY))
        self.wait(2)
