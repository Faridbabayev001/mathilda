from itertools import combinations, permutations

from manim import *

from shared.style import *

COLORS = [PRIMARY, SECONDARY, HIGHLIGHT, ACCENT]


def pair(p, r=0.22):
    return VGroup(*[Circle(radius=r, color=COLORS[i], fill_color=COLORS[i], fill_opacity=0.9) for i in p]).arrange(RIGHT, buff=0.08)


class GroupsMerge(Scene):
    """Ordered pairs from 4 balls: 4 · 3 = 12; a pair and its reverse are the same group, so C(4, 2) = 12 / 2 = 6."""

    def construct(self):
        balls = pair(range(4), r=0.32).scale(1).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.5)
        self.play(FadeIn(balls, lag_ratio=0.2))

        ordered = {p: pair(p) for p in permutations(range(4), 2)}
        grid = VGroup(*ordered.values()).arrange_in_grid(rows=3, cols=4, buff=(0.7, 0.5)).move_to([-2.6, 0.2, 0])
        self.play(LaggedStart(*[FadeIn(g, shift=DOWN * 0.2) for g in grid], lag_ratio=0.08), run_time=2)
        lab = MathTex(r"4 \cdot 3 = 12", color=ACCENT, font_size=44).next_to(grid, DOWN, buff=0.5)
        self.play(Write(lab))
        self.wait(0.4)

        # Merge each pair with its reverse
        groups = VGroup()
        targets = []
        for c in combinations(range(4), 2):
            g = VGroup(pair(c), MathTex("=", font_size=30, color=MUTED), pair(c[::-1])).arrange(RIGHT, buff=0.12)
            groups.add(g)
        groups.arrange_in_grid(rows=6, cols=1, buff=0.25).move_to([4.2, -0.2, 0])
        anims = []
        for c, g in zip(combinations(range(4), 2), groups):
            anims.append(ReplacementTransform(ordered[c], g[0]))
            anims.append(ReplacementTransform(ordered[c[::-1]], g[2]))
            anims.append(FadeIn(g[1]))
        self.play(*anims, run_time=2.2)
        boxes = VGroup(*[SurroundingRectangle(g, color=MUTED, buff=0.08, stroke_width=2) for g in groups])
        self.play(Create(boxes))

        res = MathTex(r"C_4^2 = \frac{4 \cdot 3}{2!} = 6", color=SECONDARY, font_size=BODY_SIZE + 4).move_to([-2.6, -0.4, 0])
        law = MathTex(r"C_n^k = \frac{n!}{k!\,(n-k)!}", font_size=BODY_SIZE + 4).next_to(res, DOWN, buff=0.6)
        self.play(FadeOut(lab), Write(res))
        self.play(Write(law))
        self.wait(2)
