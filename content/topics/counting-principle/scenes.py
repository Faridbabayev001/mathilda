from manim import *

from shared.style import *

FIRST = [PRIMARY, SECONDARY, HIGHLIGHT]   # 3 choices: colours


def second(kind: int, color: str) -> VMobject:
    """2 choices: a square or a triangle, drawn in the colour chosen first."""
    if kind == 0:
        return Square(0.42, color=color, fill_color=color, fill_opacity=0.85)
    return Triangle(color=color, fill_color=color, fill_opacity=0.85).scale(0.27)


class ChoiceTree(Scene):
    """3 colours, then 2 shapes: every colour branches into 2, so there are 3 · 2 = 6 outcomes."""

    def construct(self):
        root = np.array([-6.0, 0, 0])
        self.play(FadeIn(Dot(root, color=TEXT_COLOR)))
        mids = [np.array([-3.2, y, 0]) for y in (2.4, 0, -2.4)]
        level1 = VGroup(*[Line(root, m, color=MUTED, stroke_width=3) for m in mids])
        dots1 = VGroup(*[Circle(radius=0.26, color=c, fill_color=c, fill_opacity=0.9).move_to(m) for m, c in zip(mids, FIRST)])
        self.play(Create(level1), FadeIn(dots1))
        c1 = MathTex("3", color=ACCENT, font_size=48).move_to([-3.2, 3.4, 0])
        self.play(Write(c1))

        leaves, lines2 = VGroup(), VGroup()
        rows = VGroup()
        for i, (m, c) in enumerate(zip(mids, FIRST)):
            for k in range(2):
                p = np.array([0.0, m[1] + (0.65 if k == 0 else -0.65), 0])
                lines2.add(Line(m + RIGHT * 0.28, p + LEFT * 0.3, color=MUTED, stroke_width=3))
                leaves.add(second(k, c).move_to(p))
                pair = VGroup(Circle(radius=0.2, color=c, fill_color=c, fill_opacity=0.9), second(k, c).scale(0.8)).arrange(RIGHT, buff=0.15)
                rows.add(pair)
        self.play(Create(lines2), LaggedStart(*[FadeIn(l, scale=0.5) for l in leaves], lag_ratio=0.15), run_time=1.8)
        c2 = MathTex(r"\times 2", color=ACCENT, font_size=48).move_to([0.0, 3.4, 0])
        self.play(Write(c2))

        rows.arrange_in_grid(rows=3, cols=2, buff=(0.7, 0.45)).move_to([3.4, 0.6, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in rows], lag_ratio=0.15), run_time=1.6)
        total = MathTex(r"3 \cdot 2 = 6", color=ACCENT, font_size=TITLE_SIZE).next_to(rows, DOWN, buff=0.6)
        self.play(Write(total))
        rule = MathTex(r"n_1 \cdot n_2 \cdot \ldots \cdot n_k", font_size=BODY_SIZE + 2).next_to(total, DOWN, buff=0.5)
        self.play(FadeIn(rule))
        self.wait(2)
