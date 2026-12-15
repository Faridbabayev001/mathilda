from manim import *

from shared.style import *


class ReduceStepByStep(Scene):
    """2 + 3·(8 − 4): brackets first, then multiplication, then addition."""

    def construct(self):
        size = TITLE_SIZE
        l0 = MathTex("2", "+", "3", r"\cdot", "(8 - 4)", font_size=size, color=TEXT_COLOR)
        l1 = MathTex("2", "+", "3", r"\cdot", "4", font_size=size, color=TEXT_COLOR)
        l2 = MathTex("2", "+", "12", font_size=size, color=TEXT_COLOR)
        l3 = MathTex("14", font_size=size, color=ACCENT)
        lines = VGroup(l0, l1, l2, l3).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(LEFT * 2.2)
        eqs = VGroup(*[MathTex("=", font_size=size, color=MUTED).next_to(l, LEFT, buff=0.4) for l in (l1, l2, l3)])
        for eq in eqs:
            eq.set_x(l0.get_left()[0] - 0.55)

        self.play(Write(l0))
        self.wait(0.5)

        steps = [
            (l0[4], l1[4], HIGHLIGHT, "1"),
            (VGroup(l1[2], l1[3], l1[4]), l2[2], SECONDARY, "2"),
            (VGroup(l2[0], l2[1], l2[2]), l3[0], ACCENT, "3"),
        ]
        prev, nxt = [l0, l1, l2], [l1, l2, l3]
        for (part, result, color, num), a, b, eq in zip(steps, prev, nxt, eqs):
            box = SurroundingRectangle(part, color=color, buff=0.1)
            badge = MathTex(num, color=BG_COLOR, font_size=30)
            circle = Circle(radius=0.25, color=color, fill_color=color, fill_opacity=1).next_to(box, RIGHT if a is not l0 else UP, buff=0.15)
            badge.move_to(circle)
            self.play(Create(box), FadeIn(circle), FadeIn(badge), part.animate.set_color(color))
            rest = [m for m in b if m is not result]
            self.play(Write(eq), *[TransformFromCopy(a[i], m) for i, m in enumerate(b) if m is not result and i < len(a) and a[i] is not part],
                      TransformFromCopy(part, result.set_color(color)), run_time=1.0)
            self.play(FadeOut(box), FadeOut(circle), FadeOut(badge))
        self.play(Circumscribe(l3, color=ACCENT))

        order = VGroup()
        for num, tex, color in (("1", r"(\;\;)", HIGHLIGHT), ("2", r"\cdot \quad :", SECONDARY), ("3", r"+ \quad -", ACCENT)):
            dot = Circle(radius=0.3, color=color, fill_color=color, fill_opacity=1)
            n = MathTex(num, color=BG_COLOR, font_size=36).move_to(dot)
            op = MathTex(tex, color=color, font_size=TITLE_SIZE)
            order.add(VGroup(VGroup(dot, n), op).arrange(RIGHT, buff=0.5))
        order.arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(RIGHT * 4)
        self.play(LaggedStart(*[FadeIn(o, shift=LEFT * 0.3) for o in order], lag_ratio=0.3))
        self.wait(2)


def dots(rows, cols, color):
    return VGroup(*[Dot(radius=0.15, color=color).move_to(RIGHT * c * 0.48 + DOWN * r * 0.48)
                    for r in range(rows) for c in range(cols)])


class WhyMultiplyFirst(Scene):
    """2 + 3·4 is 14 dots; (2 + 3)·4 is 20 dots."""

    def construct(self):
        left_two = dots(1, 2, SECONDARY)
        left_rows = dots(3, 4, PRIMARY)
        left = VGroup(left_two, left_rows).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(LEFT * 3.8 + UP * 0.7)
        f_left = colored_tex("2", "+", r"3 \cdot 4", "=", "14", colors={0: SECONDARY, 2: PRIMARY, 4: ACCENT},
                             size=TITLE_SIZE).next_to(left, DOWN, buff=0.8)

        right_rows = VGroup(dots(2, 4, SECONDARY), dots(3, 4, PRIMARY)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        right = right_rows.move_to(RIGHT * 3.8 + UP * 0.7)
        f_right = colored_tex("(2 + 3)", r"\cdot", "4", "=", "20", colors={0: HIGHLIGHT, 4: ACCENT},
                              size=TITLE_SIZE).next_to(right, DOWN, buff=0.8).align_to(f_left, DOWN)

        self.play(Write(f_left))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in left_two], lag_ratio=0.2))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in left_rows], lag_ratio=0.05))
        self.wait(0.5)

        self.play(Write(f_right))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in right_rows[0]], lag_ratio=0.05))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in right_rows[1]], lag_ratio=0.05))
        brace = Brace(right_rows, LEFT, color=HIGHLIGHT)
        five = MathTex("5", color=HIGHLIGHT).next_to(brace, LEFT)
        self.play(GrowFromCenter(brace), Write(five))

        neq = MathTex(r"\neq", font_size=TITLE_SIZE, color=HIGHLIGHT).move_to((f_left.get_center() + f_right.get_center()) / 2)
        self.play(Write(neq))
        self.wait(2)
