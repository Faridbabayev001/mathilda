from itertools import permutations

from manim import *

from shared.style import *

COLORS = [PRIMARY, SECONDARY, HIGHLIGHT, ACCENT]


def row(order, r=0.2, buff=0.1):
    return VGroup(*[Circle(radius=r, color=COLORS[i], fill_color=COLORS[i], fill_opacity=0.9) for i in order]).arrange(RIGHT, buff=buff)


class OrderingBalls(Scene):
    """3 balls can be lined up in 3 · 2 · 1 = 6 ways; a fourth ball multiplies that by 4: 4! = 24."""

    def construct(self):
        # Three slots filled one at a time: 3 choices, then 2, then 1
        slots = VGroup(*[Square(0.9, color=MUTED, stroke_width=3) for _ in range(3)]).arrange(RIGHT, buff=0.25).move_to([-3.6, 2.6, 0])
        self.play(Create(slots))
        counts = VGroup(*[MathTex(str(n), color=ACCENT, font_size=44).next_to(s, DOWN, buff=0.2) for n, s in zip((3, 2, 1), slots)])
        for k in range(3):
            ball = Circle(radius=0.3, color=COLORS[k], fill_color=COLORS[k], fill_opacity=0.9).move_to(slots[k])
            self.play(FadeIn(ball, scale=0.5), Write(counts[k]), run_time=0.6)
        prod3 = MathTex(r"3 \cdot 2 \cdot 1 = 3! = 6", color=ACCENT, font_size=40).next_to(slots, RIGHT, buff=0.6)
        self.play(Write(prod3))

        perms3 = VGroup(*[row(p, r=0.24) for p in permutations(range(3))])
        perms3.arrange_in_grid(rows=2, cols=3, buff=(0.6, 0.4)).move_to([-3.3, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in perms3], lag_ratio=0.15), run_time=1.6)
        self.wait(0.5)

        # A fourth ball can go into 4 places in each of the 6 rows
        perms4 = VGroup(*[row(p, r=0.13, buff=0.05) for p in permutations(range(4))])
        perms4.arrange_in_grid(rows=6, cols=4, buff=(0.4, 0.22)).move_to([3.5, -1.1, 0])
        self.play(LaggedStart(*[FadeIn(p, scale=0.6) for p in perms4], lag_ratio=0.04), run_time=2.4)
        prod4 = MathTex(r"4! = 4 \cdot 3! = 24", color=SECONDARY, font_size=40).next_to(perms4, UP, buff=0.35)
        self.play(Write(prod4))

        law = MathTex(r"n! = n \cdot (n-1) \cdot \ldots \cdot 2 \cdot 1", font_size=BODY_SIZE + 2).to_edge(DOWN, buff=0.5).shift(LEFT * 3.3)
        self.play(Write(law))
        self.wait(2)
