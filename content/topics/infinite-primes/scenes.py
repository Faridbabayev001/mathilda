from manim import *

from shared.style import *


class EuclidProof(Scene):
    """Multiply all the primes in a finite list and add 1: the new number leaves remainder 1 for each, so a new prime exists."""

    def construct(self):
        lst = MathTex(r"\{\,2,\ 3,\ 5,\ 7\,\}", font_size=TITLE_SIZE).to_edge(UP, buff=0.5)
        self.play(Write(lst))
        q = MathTex("?", color=HIGHLIGHT, font_size=TITLE_SIZE).next_to(lst, RIGHT, buff=0.3)
        self.play(FadeIn(q, scale=1.5))

        n = MathTex("N", "=", r"2\cdot 3\cdot 5\cdot 7", "+", "1", "=", "211", font_size=BODY_SIZE + 6).next_to(lst, DOWN, buff=0.6)
        n[2].set_color(PRIMARY)
        n[4].set_color(ACCENT)
        n[6].set_color(ACCENT)
        self.play(Write(n))

        rems = VGroup(*[MathTex(rf"211 = {p}\cdot {211 // p} + 1", font_size=38) for p in (2, 3, 5, 7)])
        rems.arrange_in_grid(rows=2, cols=2, buff=(1.2, 0.35)).next_to(n, DOWN, buff=0.6)
        for r in rems:
            r[0][-1].set_color(ACCENT)
        self.play(LaggedStart(*[Write(r) for r in rems], lag_ratio=0.3), run_time=2.4)
        prime = MathTex(r"211 \notin \{2, 3, 5, 7\}", color=ACCENT, font_size=BODY_SIZE + 4).next_to(rems, DOWN, buff=0.6)
        self.play(Write(prime))
        self.wait(0.8)

        # A longer list: N is not prime itself, but its prime factors are new
        self.play(FadeOut(VGroup(n, rems, prime, q)))
        lst2 = MathTex(r"\{\,2,\ 3,\ 5,\ 7,\ 11,\ 13\,\}", font_size=TITLE_SIZE)
        lst2.move_to(lst)
        self.play(TransformMatchingShapes(lst, lst2))
        n2 = MathTex(r"N = 2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13 + 1 = 30031", font_size=BODY_SIZE + 2).next_to(lst2, DOWN, buff=0.6)
        f2 = MathTex("30031", "=", "59", r"\cdot", "509", font_size=BODY_SIZE + 6).next_to(n2, DOWN, buff=0.5)
        f2[2].set_color(ACCENT)
        f2[4].set_color(ACCENT)
        self.play(Write(n2))
        self.play(Write(f2))
        conc = MathTex(r"59,\ 509 \notin \{2, 3, 5, 7, 11, 13\}", color=ACCENT, font_size=BODY_SIZE + 2).next_to(f2, DOWN, buff=0.5)
        self.play(Write(conc))
        inf = MathTex(r"\infty", color=ACCENT, font_size=110).to_corner(DR, buff=0.6)
        self.play(FadeIn(inf, scale=0.5))
        self.wait(2)
