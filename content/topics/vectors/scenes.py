from manim import *

from shared.style import *

V = np.array([2.4, 1.4, 0])  # the vector a


def arrow(start, vec, color, width=6):
    return Arrow(start, start + vec, buff=0, color=color, stroke_width=width, max_tip_length_to_length_ratio=0.18)


class ArrowsWithDirection(Scene):
    """A vector is an arrow: length and direction. Moved copies are the same vector; a turned one is not; −a points back."""

    def construct(self):
        grid = NumberPlane(x_range=[-7.5, 7.5, 1], y_range=[-4.5, 4.5, 1],
                           background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.35},
                           axis_config={"stroke_opacity": 0})
        self.add(grid)

        A = np.array([-5.5, -2.2, 0])
        a = arrow(A, V, ACCENT)
        la = MathTex(r"\vec a", color=ACCENT, font_size=48).next_to(a.get_center(), UL, buff=0.15)
        start = Dot(A, color=TEXT_COLOR, radius=0.07)
        self.play(FadeIn(start), GrowArrow(a), Write(la))

        # Length and direction
        length = BraceBetweenPoints(A, A + V, direction=rotate_vector(normalize(V), -PI / 2), color=PRIMARY)
        llen = MathTex(r"|\vec a|", color=PRIMARY, font_size=40).next_to(length.get_center(), rotate_vector(normalize(V), -PI / 2), buff=0.35)
        ang = Arc(radius=0.8, start_angle=0, angle=np.arctan2(V[1], V[0]), arc_center=A, color=SECONDARY, stroke_width=4)
        base = DashedLine(A, A + RIGHT * 1.3, color=SECONDARY, stroke_width=2)
        self.play(GrowFromCenter(length), Write(llen))
        self.play(Create(base), Create(ang))
        self.wait(0.5)
        self.play(FadeOut(length), FadeOut(llen), FadeOut(base), FadeOut(ang))

        # Same length and direction anywhere: the same vector
        spots = [np.array([-1.5, 0.8, 0]), np.array([1.8, -2.6, 0]), np.array([-4.8, 1.2, 0])]
        copies = VGroup(*[arrow(p, V, ACCENT) for p in spots])
        self.play(LaggedStart(*[TransformFromCopy(a, c) for c in copies], lag_ratio=0.3), run_time=2)
        eq_full = MathTex(r"\vec a", "=", r"\vec a", "=", r"\vec a", color=ACCENT, font_size=48).to_corner(UR, buff=0.5)
        self.play(Write(eq_full))
        self.wait(0.6)

        # Same length, different direction: a different vector
        P = np.array([2.6, 0.6, 0])
        turned = arrow(P, rotate_vector(V, 1.2), HIGHLIGHT)
        lb = MathTex(r"\vec b", color=HIGHLIGHT, font_size=48).next_to(turned.get_center(), RIGHT, buff=0.2)
        neq = MathTex(r"\vec b \ne \vec a", color=HIGHLIGHT, font_size=44).next_to(eq_full, DOWN, buff=0.4, aligned_edge=RIGHT)
        self.play(GrowArrow(turned), Write(lb), Write(neq))
        self.wait(0.6)

        # Opposite vector
        Q = np.array([5.6, -1.0, 0])
        opp = arrow(Q, -V, SECONDARY)
        lo = MathTex(r"-\vec a", color=SECONDARY, font_size=48).next_to(opp.get_center(), DR, buff=0.1)
        self.play(GrowArrow(opp), Write(lo))
        self.wait(2)
