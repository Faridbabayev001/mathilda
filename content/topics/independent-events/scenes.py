from manim import *

from shared.style import *


class TreeDiagram(Scene):
    """A coin, then a die: along each path of the tree the probabilities multiply, P(A∩B) = 1/2 · 1/6 = 1/12."""

    def construct(self):
        root = np.array([-6.0, 0, 0])
        mid = [np.array([-2.6, 1.8, 0]), np.array([-2.6, -1.8, 0])]
        leaves = [np.array([1.0, 2.8, 0]), np.array([1.0, 0.8, 0]), np.array([1.0, -0.8, 0]), np.array([1.0, -2.8, 0])]
        dot = lambda p, c=TEXT_COLOR: Dot(p, radius=0.1, color=c)
        self.play(FadeIn(dot(root)))

        first = VGroup(Line(root, mid[0], color=MUTED, stroke_width=4), Line(root, mid[1], color=MUTED, stroke_width=4))
        lab1 = VGroup(MathTex(r"\tfrac12", font_size=36).move_to((root + mid[0]) / 2 + UP * 0.35),
                      MathTex(r"\tfrac12", font_size=36).move_to((root + mid[1]) / 2 + DOWN * 0.35))
        ev1 = VGroup(MathTex("A", color=ACCENT, font_size=40).next_to(mid[0], UP, buff=0.15),
                     MathTex(r"\bar A", font_size=40).next_to(mid[1], DOWN, buff=0.15))
        self.play(Create(first), FadeIn(dot(mid[0])), FadeIn(dot(mid[1])))
        self.play(Write(lab1), Write(ev1))

        second, lab2, ev2 = VGroup(), VGroup(), VGroup()
        for k, leaf in enumerate(leaves):
            m = mid[k // 2]
            second.add(Line(m, leaf, color=MUTED, stroke_width=4))
            p = r"\tfrac16" if k % 2 == 0 else r"\tfrac56"
            lab2.add(MathTex(p, font_size=34).move_to((m + leaf) / 2 + (UP if k % 2 == 0 else DOWN) * 0.3))
            ev2.add(MathTex("B" if k % 2 == 0 else r"\bar B", color=SECONDARY if k % 2 == 0 else TEXT_COLOR, font_size=38)
                    .next_to(leaf, RIGHT, buff=0.15))
        self.play(Create(second), *[FadeIn(dot(l)) for l in leaves])
        self.play(Write(lab2), Write(ev2))

        probs = [r"\tfrac{1}{12}", r"\tfrac{5}{12}", r"\tfrac{1}{12}", r"\tfrac{5}{12}"]
        prods = VGroup(*[MathTex(rf"= {p}", font_size=34).next_to(e, RIGHT, buff=0.3) for p, e in zip(probs, ev2)])

        # Highlight the path A then B
        path = VGroup(Line(root, mid[0], color=ACCENT, stroke_width=8), Line(mid[0], leaves[0], color=SECONDARY, stroke_width=8))
        self.play(Create(path), run_time=1.5)
        self.play(Write(prods[0]))
        self.play(FadeIn(prods[1:]))
        check = MathTex(r"\tfrac{1}{12} + \tfrac{5}{12} + \tfrac{1}{12} + \tfrac{5}{12} = 1", color=MUTED, font_size=32).to_edge(DOWN, buff=0.3).shift(RIGHT * 2.5)

        law = MathTex(r"P(A \cap B) = P(A)\cdot P(B)", font_size=BODY_SIZE + 2).to_corner(UR, buff=0.4)
        ex = MathTex(r"\tfrac12 \cdot \tfrac16 = \tfrac{1}{12}", color=ACCENT, font_size=BODY_SIZE + 2).next_to(law, DOWN, buff=0.3)
        self.play(Write(law))
        self.play(Write(ex))
        self.play(FadeIn(check))
        self.wait(2)
