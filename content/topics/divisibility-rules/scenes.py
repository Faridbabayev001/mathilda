from manim import *

from shared.style import *

C = 0.13  # cell size


def hundred(pos):
    """A 10×10 block; the top-right cell is the "+1" that is left over from 99."""
    g = VGroup(*[Square(C, stroke_width=0.6, stroke_color=BG_COLOR, fill_color=PRIMARY, fill_opacity=0.9)
                 .move_to(pos + np.array([(i - 4.5) * C, (j - 4.5) * C, 0])) for j in range(10) for i in range(10)])
    g[-1].set_fill(ACCENT, 1)
    return g


def ten(pos):
    g = VGroup(*[Square(C, stroke_width=0.6, stroke_color=BG_COLOR, fill_color=SECONDARY, fill_opacity=0.9)
                 .move_to(pos + np.array([0, (j - 4.5) * C, 0])) for j in range(10)])
    g[-1].set_fill(ACCENT, 1)
    return g


class DigitSum(Scene):
    """372 as blocks: every hundred is 99 + 1 and every ten is 9 + 1; the leftover ones add up to the digit sum 3 + 7 + 2."""

    def construct(self):
        num = MathTex("372", "=", r"3\cdot 100", "+", r"7\cdot 10", "+", "2", font_size=BODY_SIZE + 6).to_edge(UP, buff=0.4)
        num[2].set_color(PRIMARY)
        num[4].set_color(SECONDARY)
        num[6].set_color(ACCENT)
        self.play(Write(num))

        y = 0.6
        hs = VGroup(*[hundred(np.array([-5.6 + k * 1.55, y, 0])) for k in range(3)])
        ts = VGroup(*[ten(np.array([-0.9 + k * 0.32, y, 0])) for k in range(7)])
        ones = VGroup(*[Square(C, stroke_width=0.6, stroke_color=BG_COLOR, fill_color=ACCENT, fill_opacity=1)
                        .move_to(np.array([1.6 + k * 0.3, y - 0.58, 0])) for k in range(2)])
        self.play(LaggedStart(*[FadeIn(h) for h in hs], lag_ratio=0.2), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(t) for t in ts], lag_ratio=0.1), FadeIn(ones), run_time=1.2)

        split = MathTex("=", r"(3\cdot 99 + 7\cdot 9)", "+", "(3 + 7 + 2)", font_size=BODY_SIZE + 6).next_to(num, DOWN, buff=0.35)
        split.align_to(num[1], LEFT)
        split[1].set_color(PRIMARY)
        split[3].set_color(ACCENT)
        self.play(Write(split))

        # Pull out the "+1" cells: they collect into a pile of 3 + 7 + 2 = 12
        singles = VGroup(*[h[-1] for h in hs], *[t[-1] for t in ts], *ones)
        pile = VGroup(*[Square(0.32, stroke_width=1.5, stroke_color=BG_COLOR, fill_color=ACCENT, fill_opacity=1) for _ in range(12)])
        pile.arrange_in_grid(rows=2, buff=0.06).move_to(np.array([4.6, y, 0]))
        self.play(*[Transform(s, p) for s, p in zip(singles, pile)], run_time=2)
        twelve = MathTex("12 = 3 \\cdot 4", color=ACCENT, font_size=BODY_SIZE + 4).next_to(pile, DOWN, buff=0.35)
        self.play(Write(twelve))

        rest = VGroup(*[m for h in hs for m in h[:-1]], *[m for t in ts for m in t[:-1]])
        brace = Brace(rest, DOWN, color=PRIMARY)
        lab = MathTex(r"9 \mid 3\cdot 99 + 7\cdot 9", color=PRIMARY, font_size=36).next_to(brace, DOWN, buff=0.12)
        self.play(GrowFromCenter(brace), Write(lab))

        res = VGroup(MathTex(r"3 \mid 12 \;\Rightarrow\; 3 \mid 372", color=SECONDARY, font_size=BODY_SIZE + 2),
                     MathTex(r"9 \nmid 12 \;\Rightarrow\; 9 \nmid 372", color=HIGHLIGHT, font_size=BODY_SIZE + 2))
        res.arrange(RIGHT, buff=1.2).to_edge(DOWN, buff=0.45)
        self.play(Write(res[0]))
        self.play(Write(res[1]))
        self.wait(2)
