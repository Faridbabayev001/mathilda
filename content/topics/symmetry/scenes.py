from manim import *

from shared.style import *


def star(n, r1, r2, color):
    pts = []
    for k in range(2 * n):
        r = r1 if k % 2 == 0 else r2
        a = PI / 2 + PI * k / n
        pts.append(r * np.array([np.cos(a), np.sin(a), 0]))
    return Polygon(*pts, color=color, stroke_width=5, fill_color=color, fill_opacity=0.5)


class FoldAndTurn(Scene):
    """A butterfly-like shape folds onto itself over its axis; a five-pointed star turns onto itself by 72°."""

    def construct(self):
        # Mirror symmetry
        C1 = LEFT * 3.4
        half = VMobject(color=PRIMARY, stroke_width=5, fill_color=PRIMARY, fill_opacity=0.5)
        half.set_points_smoothly([C1 + p for p in (UP * 2.0, LEFT * 1.6 + UP * 2.2, LEFT * 2.4 + UP * 0.6, LEFT * 0.6 + UP * 0.1,
                                                   LEFT * 2.0 + DOWN * 1.6, LEFT * 0.5 + DOWN * 2.0, DOWN * 1.2)])
        half.add_line_to(C1 + UP * 2.0)
        other = half.copy().apply_matrix([[-1, 0], [0, 1]], about_point=C1).set_color(SECONDARY).set_fill(SECONDARY, 0.5)
        axis = DashedLine(C1 + UP * 2.8, C1 + DOWN * 2.6, color=ACCENT)
        self.play(FadeIn(half), FadeIn(other))
        self.play(Create(axis))
        flip = half.copy()
        self.play(Rotate(flip, PI, axis=UP, about_point=C1), run_time=1.8)
        self.play(Indicate(other, color=ACCENT, scale_factor=1.03))
        self.remove(flip)

        # Rotational symmetry
        C2 = RIGHT * 3.4
        s = star(5, 2.2, 0.9, HIGHLIGHT).move_to(C2)
        ghost = s.copy().set_fill(opacity=0).set_stroke(MUTED, 3)
        centre = Dot(C2, color=TEXT_COLOR)
        self.play(FadeIn(s), FadeIn(ghost), FadeIn(centre))
        deg = MathTex(r"72^\circ", color=HIGHLIGHT, font_size=48).next_to(s, DOWN, buff=0.3)
        for _ in range(2):
            self.play(Rotate(s, TAU / 5, about_point=C2), run_time=1.2)
        self.play(Write(deg))
        frac = MathTex(r"\frac{360^\circ}{5}", color=HIGHLIGHT, font_size=44).next_to(deg, RIGHT, buff=0.3)
        eq = MathTex("=", font_size=44).next_to(deg, LEFT, buff=0.2)
        self.play(FadeIn(frac.next_to(eq, LEFT, buff=0.2)), FadeIn(eq))
        self.wait(2)
