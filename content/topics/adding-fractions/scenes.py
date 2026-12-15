from manim import *

from shared.style import *

W = 6


def bar(parts, shaded, color, start=0, width=W, height=0.8):
    return VGroup(*[
        Rectangle(width=width / parts, height=height, stroke_width=3, color=TEXT_COLOR,
                  fill_color=color, fill_opacity=0.75 if start <= i < start + shaded else 0)
        for i in range(parts)
    ]).arrange(RIGHT, buff=0)


class CommonDenominator(Scene):
    """1/2 + 1/3: re-cut both into sixths, then add: 3/6 + 2/6 = 5/6."""

    def construct(self):
        a = bar(2, 1, SECONDARY).move_to(UP * 2.4 + RIGHT * 1)
        b = bar(3, 1, ACCENT).move_to(UP * 1.1 + RIGHT * 1)
        la = MathTex(r"\frac{1}{2}", color=SECONDARY, font_size=52).next_to(a, LEFT, buff=0.5)
        lb = MathTex(r"\frac{1}{3}", color=ACCENT, font_size=52).next_to(b, LEFT, buff=0.5)
        self.play(FadeIn(a), Write(la))
        self.play(FadeIn(b), Write(lb))
        self.wait(0.5)

        # Different part sizes: re-cut both bars into sixths
        a6 = bar(6, 3, SECONDARY).move_to(a)
        b6 = bar(6, 2, ACCENT).move_to(b)
        la6 = MathTex(r"\frac{3}{6}", color=SECONDARY, font_size=52).move_to(la)
        lb6 = MathTex(r"\frac{2}{6}", color=ACCENT, font_size=52).move_to(lb)
        self.play(Transform(a, a6), Transform(b, b6), run_time=1.2)
        self.play(Transform(la, la6), Transform(lb, lb6))
        self.wait(0.5)

        # Put both shaded pieces into one bar
        c = bar(6, 0, PRIMARY).move_to(DOWN * 0.5 + RIGHT * 1)
        self.play(FadeIn(c))
        pieces_a = VGroup(*[a[i].copy() for i in range(3)])
        pieces_b = VGroup(*[b[i].copy() for i in range(2)])
        self.play(*[p.animate.move_to(c[i]) for i, p in enumerate(pieces_a)], run_time=1)
        self.play(*[p.animate.move_to(c[3 + i]) for i, p in enumerate(pieces_b)], run_time=1)
        lc = MathTex(r"\frac{5}{6}", color=PRIMARY, font_size=52).next_to(c, LEFT, buff=0.5)
        self.play(Write(lc))

        formula = MathTex(r"\frac{1}{2}", "+", r"\frac{1}{3}", "=", r"\frac{3}{6}", "+", r"\frac{2}{6}", "=", r"\frac{5}{6}",
                          font_size=TITLE_SIZE, color=TEXT_COLOR)
        for i, col in ((0, SECONDARY), (2, ACCENT), (4, SECONDARY), (6, ACCENT), (8, PRIMARY)):
            formula[i].set_color(col)
        formula.to_edge(DOWN, buff=0.5)
        self.play(Write(formula))
        self.wait(2)
