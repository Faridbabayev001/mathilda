from manim import *

from shared.style import *


class SlideAlongTransversal(Scene):
    """The angle at the upper crossing slides down the transversal onto the lower one: corresponding angles are equal;
    turning it half a turn gives alternate angles."""

    def construct(self):
        a = 60 * DEGREES
        d = np.array([np.cos(a), np.sin(a), 0])
        P1, P2 = LEFT * 1.0 + UP * 1.3, LEFT * 1.0 + DOWN * 1.3
        P2 = P1 + (P2 - P1)[1] / d[1] * d  # second crossing on the transversal
        l1 = Line(P1 + LEFT * 5, P1 + RIGHT * 4.5, color=TEXT_COLOR, stroke_width=5)
        l2 = Line(P2 + LEFT * 4.5, P2 + RIGHT * 5, color=TEXT_COLOR, stroke_width=5)
        tr = Line(P2 - 1.6 * d, P1 + 1.6 * d, color=MUTED, stroke_width=4)
        arrows = VGroup(*[MathTex(r">", font_size=40, color=TEXT_COLOR).move_to(p + RIGHT * 3.4) for p in (P1, P2)])
        self.play(Create(l1), Create(l2), FadeIn(arrows))
        self.play(Create(tr))

        top = Sector(radius=0.75, start_angle=0, angle=a, arc_center=P1, color=PRIMARY, fill_opacity=0.7, stroke_width=0)
        tl = MathTex(r"60^\circ", color=PRIMARY, font_size=36).move_to(P1 + 1.15 * np.array([np.cos(a / 2), np.sin(a / 2), 0]))
        self.play(FadeIn(top), Write(tl))
        moving = top.copy()
        self.play(moving.animate.shift(P2 - P1), run_time=1.8)
        bl = MathTex(r"60^\circ", color=PRIMARY, font_size=36).move_to(tl.get_center() + (P2 - P1))
        self.play(Write(bl))
        self.wait(0.6)

        # Half a turn about the midpoint of the transversal segment: alternate angles
        alt = top.copy()
        self.play(Rotate(alt, PI, about_point=(P1 + P2) / 2), run_time=1.8)
        alt.set_fill(SECONDARY, 0.8)
        al = MathTex(r"60^\circ", color=SECONDARY, font_size=36).move_to(P2 - 1.15 * np.array([np.cos(a / 2), np.sin(a / 2), 0]))
        self.play(Write(al))

        # The neighbour of 60° is 120°
        co = Sector(radius=0.6, start_angle=a, angle=PI - a, arc_center=P1, color=ACCENT, fill_opacity=0.7, stroke_width=0)
        cl = MathTex(r"120^\circ", color=ACCENT, font_size=36).move_to(P1 + 1.1 * np.array([np.cos(a + (PI - a) / 2), np.sin(a + (PI - a) / 2), 0]))
        self.play(FadeIn(co), Write(cl))
        self.wait(2)
