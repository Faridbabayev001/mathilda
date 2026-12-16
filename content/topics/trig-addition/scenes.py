from manim import *

from shared.style import *

A_ = 30 * DEGREES  # α
B_ = 35 * DEGREES  # β
L = 5.0            # the hypotenuse "1" in scene units
O = np.array([-5.4, -3.2, 0])


def unit(v):
    return v / np.linalg.norm(v)


def corner(V, P1, P2, s=0.22):
    """A right-angle mark at V between the directions to P1 and P2."""
    u, w = unit(P1 - V) * s, unit(P2 - V) * s
    return VMobject(color=TEXT_COLOR, stroke_width=2).set_points_as_corners([V + u, V + u + w, V + w])


def arc_at(V, a1, a2, r, color):
    return Arc(radius=r, start_angle=a1, angle=a2 - a1, arc_center=V, color=color, stroke_width=5)


class SineOfSum(Scene):
    """Rotate by α, then by β: the height of the hypotenuse splits into sin α cos β and cos α sin β."""

    def construct(self):
        P = O + L * np.cos(B_) * np.array([np.cos(A_), np.sin(A_), 0])
        Q = O + L * np.array([np.cos(A_ + B_), np.sin(A_ + B_), 0])
        Rr = np.array([Q[0], P[1], 0])
        Pf = np.array([P[0], O[1], 0])
        Qf = np.array([Q[0], O[1], 0])

        base = Line(O + LEFT * 0.3, O + RIGHT * 4.9, color=MUTED, stroke_width=3)
        self.play(Create(base))

        # First rotation: α
        OP = Line(O, P, color=PRIMARY, stroke_width=6)
        a_arc = arc_at(O, 0, A_, 1.2, ACCENT)
        a_lab = MathTex(r"\alpha", color=ACCENT, font_size=36).move_to(O + 1.5 * np.array([np.cos(A_ / 2), np.sin(A_ / 2), 0]))
        self.play(Create(OP), Create(a_arc), Write(a_lab))
        # Second rotation: β, hypotenuse of length 1
        OQ = Line(O, Q, color=TEXT_COLOR, stroke_width=6)
        b_arc = arc_at(O, A_, A_ + B_, 0.9, HIGHLIGHT)
        b_lab = MathTex(r"\beta", color=HIGHLIGHT, font_size=36).move_to(O + 1.2 * np.array([np.cos(A_ + B_ / 2), np.sin(A_ + B_ / 2), 0]))
        one = MathTex("1", font_size=40).move_to((O + Q) / 2 + rotate_vector(unit(Q - O), PI / 2) * 0.3)
        self.play(Create(OQ), Create(b_arc), Write(b_lab), Write(one))
        PQ = Line(P, Q, color=SECONDARY, stroke_width=6)
        self.play(Create(PQ), Create(corner(P, O, Q)))
        lcb = MathTex(r"\cos\beta", color=PRIMARY, font_size=34).move_to(O + (P - O) * 0.7 + rotate_vector(unit(P - O), -PI / 2) * 0.35)
        lsb = MathTex(r"\sin\beta", color=SECONDARY, font_size=34).move_to((P + Q) / 2 + rotate_vector(unit(Q - P), -PI / 2) * 0.5)
        self.play(Write(lcb), Write(lsb))
        self.wait(0.5)

        # Height of P and the extra height from P to Q
        hP = Line(P, Pf, color=ACCENT, stroke_width=7)
        hQ = Line(Q, Rr, color=HIGHLIGHT, stroke_width=7)
        PR = DashedLine(P, Rr, color=MUTED, stroke_width=3)
        lhP = MathTex(r"\sin\alpha\cos\beta", color=ACCENT, font_size=32).next_to(hP, RIGHT, buff=0.15)
        q_arc = arc_at(Q, -PI / 2, -PI / 2 + A_, 0.7, ACCENT)
        q_lab = MathTex(r"\alpha", color=ACCENT, font_size=32).move_to(Q + 1.0 * np.array([np.cos(-PI / 2 + A_ / 2), np.sin(-PI / 2 + A_ / 2), 0]))
        lhQ = MathTex(r"\cos\alpha\sin\beta", color=HIGHLIGHT, font_size=32).next_to(hQ, LEFT, buff=0.15)
        lhQ.add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.05)
        self.play(Create(hP), Create(corner(Pf, P, O)))
        self.play(Write(lhP))
        self.play(Create(PR), Create(hQ), Create(corner(Rr, Q, P)))
        self.play(Create(q_arc), Write(q_lab))
        self.play(Write(lhQ))

        # The height of P slides under Q: together the two pieces are the height of Q
        self.play(hP.copy().animate.move_to((Rr + Qf) / 2), run_time=1.5)
        lsum = MathTex(r"\sin(\alpha+\beta)", font_size=36).next_to(Q, UP, buff=0.25)
        self.play(Write(lsum), Flash(Q, color=TEXT_COLOR))

        res = MathTex(r"\sin(\alpha+\beta)", "=", r"\sin\alpha\cos\beta", "+", r"\cos\alpha\sin\beta", font_size=BODY_SIZE + 2)
        res[2].set_color(ACCENT)
        res[4].set_color(HIGHLIGHT)
        res.to_corner(UR, buff=0.5).shift(DOWN * 0.3)
        self.play(Write(res))
        self.play(Circumscribe(res, color=ACCENT))
        self.wait(2)
