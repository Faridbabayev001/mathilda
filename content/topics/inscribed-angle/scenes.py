from manim import *

from shared.style import *


class VertexMoves(Scene):
    """The vertex P slides along the arc; the angle APB stays the same and equals half the central angle AOB."""

    def construct(self):
        O = LEFT * 2.4
        R = 2.8
        circle = Circle(radius=R, color=TEXT_COLOR, stroke_width=4).move_to(O)
        pt = lambda deg: O + R * np.array([np.cos(deg * DEGREES), np.sin(deg * DEGREES), 0])
        A, B = pt(-140), pt(-40)
        self.play(Create(circle))
        dots = VGroup(Dot(A, color=TEXT_COLOR), Dot(B, color=TEXT_COLOR), Dot(O, color=MUTED))
        labs = VGroup(MathTex("A", font_size=40).next_to(A, DL, buff=0.1), MathTex("B", font_size=40).next_to(B, DR, buff=0.1),
                      MathTex("O", font_size=40, color=MUTED).next_to(O, DOWN, buff=0.15))
        arc = Arc(radius=R, start_angle=-140 * DEGREES, angle=100 * DEGREES, arc_center=O, color=ACCENT, stroke_width=8)
        self.play(FadeIn(dots), FadeIn(labs), Create(arc))

        # Central angle
        central = VGroup(Line(O, A, color=SECONDARY, stroke_width=4), Line(O, B, color=SECONDARY, stroke_width=4),
                         Sector(radius=0.6, start_angle=-140 * DEGREES, angle=100 * DEGREES, arc_center=O,
                                color=SECONDARY, fill_opacity=0.8, stroke_width=0))
        self.play(Create(central))

        t = ValueTracker(90)
        P = lambda: pt(t.get_value())

        def inscribed():
            p = P()
            a1 = np.arctan2(*(A - p)[1::-1])
            a2 = np.arctan2(*(B - p)[1::-1])
            start, sweep = a1, (a2 - a1) % TAU
            if sweep > PI:
                start, sweep = a2, TAU - sweep
            return VGroup(Line(p, A, color=PRIMARY, stroke_width=5), Line(p, B, color=PRIMARY, stroke_width=5),
                          Sector(radius=0.7, start_angle=start, angle=sweep, arc_center=p, color=PRIMARY, fill_opacity=0.8, stroke_width=0),
                          Dot(p, color=PRIMARY, radius=0.11))

        ins = always_redraw(inscribed)
        self.play(FadeIn(ins))
        res = VGroup(MathTex(r"\angle AOB = 100^\circ", color=SECONDARY, font_size=44),
                     MathTex(r"\angle APB = 50^\circ", color=PRIMARY, font_size=44),
                     MathTex(r"\angle APB = \tfrac12 \angle AOB", font_size=44)).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        res.move_to(RIGHT * 4.0 + UP * 1.4)
        self.play(Write(res[0]))
        self.play(Write(res[1]))
        for v in (150, 30, 120):
            self.play(t.animate.set_value(v), run_time=1.6)
        self.play(Write(res[2]))
        self.wait(2)
