from manim import *

from shared.style import *


class CirclesFromCentres(Scene):
    """The bisectors meet at I and the inscribed circle grows from it; the perpendicular bisectors meet at O
    and the circumscribed circle grows from that."""

    def construct(self):
        A, B, C = np.array([-5.2, -1.2, 0]), np.array([-0.4, -1.2, 0]), np.array([-3.8, 2.2, 0])
        tri = Polygon(A, B, C, color=TEXT_COLOR, stroke_width=5)
        self.play(Create(tri))
        a, b, c = np.linalg.norm(B - C), np.linalg.norm(A - C), np.linalg.norm(A - B)
        I = (a * A + b * B + c * C) / (a + b + c)
        s = (a + b + c) / 2
        area = 0.5 * abs((B - A)[0] * (C - A)[1] - (B - A)[1] * (C - A)[0])
        r = area / s

        # Angle bisectors meet at I
        def toward(P, target):
            return Line(P, P + 1.15 * (target - P), color=SECONDARY, stroke_width=3)
        bis = VGroup(toward(A, I), toward(B, I), toward(C, I))
        self.play(Create(bis), run_time=1.3)
        idot = Dot(I, color=SECONDARY, radius=0.1)
        self.play(GrowFromCenter(idot))
        rad = ValueTracker(0.01)
        inc = always_redraw(lambda: Circle(radius=rad.get_value(), color=SECONDARY, stroke_width=5).move_to(I))
        self.add(inc)
        self.play(rad.animate.set_value(r), run_time=1.5)
        inc.clear_updaters()
        self.play(FadeOut(bis))

        # Perpendicular bisectors meet at O
        def circumcentre(A, B, C):
            d = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]))
            ux = ((A @ A) * (B[1] - C[1]) + (B @ B) * (C[1] - A[1]) + (C @ C) * (A[1] - B[1])) / d
            uy = ((A @ A) * (C[0] - B[0]) + (B @ B) * (A[0] - C[0]) + (C @ C) * (B[0] - A[0])) / d
            return np.array([ux, uy, 0])
        O = circumcentre(A, B, C)
        R = np.linalg.norm(A - O)
        perps = VGroup()
        for P, Q in ((A, B), (B, C), (C, A)):
            M = (P + Q) / 2
            perps.add(DashedLine(M, M + 1.15 * (O - M) if np.linalg.norm(O - M) > 0.2 else M, color=PRIMARY, stroke_width=3))
        self.play(Create(perps), run_time=1.3)
        odot = Dot(O, color=PRIMARY, radius=0.1)
        self.play(GrowFromCenter(odot))
        rad2 = ValueTracker(0.01)
        circ = always_redraw(lambda: Circle(radius=rad2.get_value(), color=PRIMARY, stroke_width=5).move_to(O))
        self.add(circ)
        self.play(rad2.animate.set_value(R), run_time=1.8)
        circ.clear_updaters()
        res = VGroup(MathTex(r"r = \frac{S}{p}", font_size=48, color=SECONDARY),
                     MathTex(r"R = \frac{abc}{4S}", font_size=48, color=PRIMARY)).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        res.move_to(RIGHT * 4.6 + UP * 1.0)
        self.play(Write(res))
        self.wait(2)
