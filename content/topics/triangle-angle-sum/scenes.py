from manim import *

from shared.style import *

COLS = [PRIMARY, SECONDARY, ACCENT]


class TearCorners(Scene):
    """The three corners of a triangle are torn off and placed side by side: they make a straight angle, 180°."""

    def construct(self):
        A, B, C = np.array([-5.0, -1.5, 0]), np.array([0.6, -1.5, 0]), np.array([-1.8, 2.3, 0])
        tri = Polygon(A, B, C, color=TEXT_COLOR, stroke_width=5)
        self.play(Create(tri))
        r = 0.75

        def corner(P, Q, R, color):
            a1 = np.arctan2(*(Q - P)[1::-1])
            a2 = np.arctan2(*(R - P)[1::-1])
            start, ang = a1, (a2 - a1) % TAU
            if ang > PI:
                start, ang = a2, TAU - ang
            return Sector(radius=r, start_angle=start, angle=ang, arc_center=P, color=color, fill_opacity=0.85, stroke_width=0), start, ang

        sa, a_start, a_ang = corner(A, B, C, COLS[0])
        sb, b_start, b_ang = corner(B, C, A, COLS[1])
        sc, c_start, c_ang = corner(C, A, B, COLS[2])
        labels = VGroup(MathTex(r"\alpha", color=COLS[0]).next_to(sa, RIGHT, buff=-0.05).shift(UP * 0.05),
                        MathTex(r"\beta", color=COLS[1]).next_to(sb, LEFT, buff=-0.05).shift(UP * 0.05),
                        MathTex(r"\gamma", color=COLS[2]).next_to(sc, DOWN, buff=0.0))
        self.play(FadeIn(sa), FadeIn(sb), FadeIn(sc), FadeIn(labels))
        self.wait(0.4)

        # Lay them along a straight line at P: α from 0, γ next, β last
        P = np.array([3.6, -0.6, 0])
        base = DashedLine(P + LEFT * 2.2, P + RIGHT * 2.2, color=MUTED)
        self.play(Create(base))
        pa, pb, pc = sa.copy(), sb.copy(), sc.copy()
        self.play(pa.animate.rotate(-a_start, about_point=A).shift(P - A), run_time=1.2)
        self.play(pc.animate.rotate(a_ang - c_start, about_point=C).shift(P - C), run_time=1.2)
        self.play(pb.animate.rotate(a_ang + c_ang - b_start, about_point=B).shift(P - B), run_time=1.2)
        arc = Arc(radius=1.05, start_angle=0, angle=PI, arc_center=P, color=TEXT_COLOR, stroke_width=3)
        res = MathTex(r"\alpha + \beta + \gamma = 180^\circ", font_size=TITLE_SIZE - 8).move_to(RIGHT * 3.4 + UP * 2.4)
        res[0][0].set_color(COLS[0])
        res[0][2].set_color(COLS[1])
        res[0][4].set_color(COLS[2])
        self.play(Create(arc), Write(res))
        self.wait(2)
