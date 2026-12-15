from manim import *

from shared.style import *


class ThreeLinesMeet(Scene):
    """As the top vertex moves, the three medians still meet at one point (and the centroid cuts each 2 : 1)."""

    def construct(self):
        A, B = np.array([-5.6, -2.4, 0]), np.array([0.6, -2.4, 0])
        x, y = ValueTracker(-3.8), ValueTracker(2.4)
        C = lambda: np.array([x.get_value(), y.get_value(), 0])
        tri = always_redraw(lambda: Polygon(A, B, C(), color=TEXT_COLOR, stroke_width=5))
        self.play(Create(tri))

        def medians():
            c = C()
            return VGroup(Line(A, (B + c) / 2, color=PRIMARY, stroke_width=4),
                          Line(B, (A + c) / 2, color=SECONDARY, stroke_width=4),
                          Line(c, (A + B) / 2, color=ACCENT, stroke_width=4))

        def mids():
            c = C()
            return VGroup(*[Dot(p, radius=0.07, color=MUTED) for p in ((B + c) / 2, (A + c) / 2, (A + B) / 2)])

        med = always_redraw(medians)
        md = always_redraw(mids)
        self.play(FadeIn(md))
        self.play(Create(med), run_time=1.5)
        G = always_redraw(lambda: Dot((A + B + C()) / 3, radius=0.13, color=HIGHLIGHT))
        self.play(GrowFromCenter(G))

        lab = MathTex(r"CG : GM = 2 : 1", font_size=48, color=TEXT_COLOR).move_to(RIGHT * 4.2 + UP * 2.4)
        letters = always_redraw(lambda: VGroup(
            MathTex("A", font_size=40).next_to(A, DL, buff=0.1),
            MathTex("B", font_size=40).next_to(B, DR, buff=0.1),
            MathTex("C", font_size=40).next_to(C(), UP, buff=0.12),
            MathTex("M", font_size=40, color=ACCENT).next_to((A + B) / 2, DOWN, buff=0.15),
            MathTex("G", font_size=40, color=HIGHLIGHT).next_to((A + B + C()) / 3, RIGHT, buff=0.15),
        ))
        self.play(FadeIn(letters))
        self.play(Write(lab))
        for nx, ny in ((-0.5, 2.8), (-5.0, 1.0), (-4.4, 2.9)):
            self.play(x.animate.set_value(nx), y.animate.set_value(ny), run_time=1.6)
        self.wait(0.5)

        # The other two families meet too: show the three altitudes for the final triangle
        c = C()
        def foot(P, Q, R):
            d = R - Q
            return Q + np.dot(P - Q, d) / np.dot(d, d) * d
        alts = VGroup(*[DashedLine(P, foot(P, Q, R), color=MUTED, stroke_width=3) for P, Q, R in ((A, B, c), (B, c, A), (c, A, B))])
        self.play(Create(alts), run_time=1.2)
        # Orthocentre: intersection of two altitudes
        f1, f2 = foot(A, B, c), foot(B, c, A)
        d1, d2 = f1 - A, f2 - B
        tt = np.linalg.solve(np.array([[d1[0], -d2[0]], [d1[1], -d2[1]]]), (B - A)[:2])
        Hp = A + tt[0] * d1
        self.play(GrowFromCenter(Dot(Hp, radius=0.11, color=MUTED)))
        self.wait(2)
