from manim import *

from shared.style import *

# U = {1, ..., 10}; A = even numbers, B = multiples of 3
A_ONLY = [2, 4, 8, 10]
BOTH = [6]
B_ONLY = [3, 9]
NEITHER = [1, 5, 7]


class VennRegions(Scene):
    """A = evens and B = multiples of 3 inside 1..10; union, intersection and difference light up in turn."""

    def construct(self):
        U = Rectangle(width=7.6, height=5.6, color=MUTED, stroke_width=3).shift(LEFT * 3.0 + DOWN * 0.3)
        lu = MathTex("U", color=MUTED, font_size=40).next_to(U.get_corner(UL), DR, buff=0.15)
        ca = Circle(radius=1.9, color=PRIMARY, stroke_width=4).move_to(U.get_center() + LEFT * 1.1)
        cb = Circle(radius=1.9, color=SECONDARY, stroke_width=4).move_to(U.get_center() + RIGHT * 1.1)
        la = MathTex("A", color=PRIMARY, font_size=44).next_to(ca, UP, buff=0.1).shift(LEFT * 0.9)
        lb = MathTex("B", color=SECONDARY, font_size=44).next_to(cb, UP, buff=0.1).shift(RIGHT * 0.9)
        self.play(Create(U), FadeIn(lu))
        self.play(Create(ca), Create(cb), Write(la), Write(lb))

        def place(values, center, cols=2):
            g = VGroup(*[MathTex(str(v), font_size=40) for v in values])
            g.arrange_in_grid(cols=cols, buff=0.35).move_to(center)
            return g

        na = place(A_ONLY, ca.get_center() + LEFT * 0.75)
        nb = place(B_ONLY, cb.get_center() + RIGHT * 0.75, cols=1)
        nboth = place(BOTH, U.get_center())
        nn = place(NEITHER, U.get_center() + DOWN * 2.35, cols=3).shift(RIGHT * 2.4)
        self.play(LaggedStart(*[FadeIn(m) for m in (*na, *nboth, *nb, *nn)], lag_ratio=0.1), run_time=2)

        sets = VGroup(MathTex(r"A = \{2, 4, 6, 8, 10\}", color=PRIMARY, font_size=36),
                      MathTex(r"B = \{3, 6, 9\}", color=SECONDARY, font_size=36)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        sets.to_edge(UP, buff=0.5).align_to(np.array([1.3, 0, 0]), LEFT)
        self.play(Write(sets))

        ops = [
            (Union(ca, cb), ACCENT, r"A \cup B = \{2, 3, 4, 6, 8, 9, 10\}"),
            (Intersection(ca, cb), HIGHLIGHT, r"A \cap B = \{6\}"),
            (Difference(ca, cb), PRIMARY, r"A \setminus B = \{2, 4, 8, 10\}"),
        ]
        labels = VGroup()
        shade = None
        for shape, color, tex in ops:
            region = shape.set_fill(color, 0.45).set_stroke(width=0)
            lab = MathTex(tex, color=color, font_size=34)
            labels.add(lab)
            labels.arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(sets, DOWN, buff=0.6).align_to(sets, LEFT)
            self.add(region)
            self.bring_to_front(ca, cb, na, nb, nboth)
            anims = [FadeIn(region), Write(lab)]
            if shade is not None:
                anims.append(FadeOut(shade))
            self.play(*anims, run_time=1.2)
            shade = region
            self.wait(0.6)
        self.play(FadeOut(shade))

        count = MathTex(r"|A \cup B| = 5 + 3 - 1 = 7", font_size=38).next_to(labels, DOWN, buff=0.6).align_to(labels, LEFT)
        self.play(Write(count))
        self.wait(2)
