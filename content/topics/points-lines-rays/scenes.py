from manim import *

from shared.style import *


class SegmentRayLine(Scene):
    """A segment has two ends, a ray grows from one endpoint, a line runs off both ways."""

    def construct(self):
        rows = [UP * 2.2, UP * 0.0, DOWN * 2.2]
        A, B = LEFT * 3.0, LEFT * 0.6

        # Point
        p = Dot(A + rows[0], radius=0.12, color=TEXT_COLOR)
        pl = MathTex("A", font_size=44).next_to(p, UP, buff=0.15)
        self.play(GrowFromCenter(p), Write(pl))
        q = Dot(B + rows[0], radius=0.12, color=TEXT_COLOR)
        ql = MathTex("B", font_size=44).next_to(q, UP, buff=0.15)
        self.play(GrowFromCenter(q), Write(ql))
        seg = Line(p.get_center(), q.get_center(), color=PRIMARY, stroke_width=6)
        self.play(Create(seg))
        st = MathTex("AB", color=PRIMARY, font_size=52).move_to(RIGHT * 4.2 + rows[0])
        self.play(Write(st))

        # Ray: grows from its endpoint
        p2 = Dot(A + rows[1], radius=0.12, color=TEXT_COLOR)
        q2 = Dot(B + rows[1], radius=0.12, color=TEXT_COLOR)
        l2 = VGroup(MathTex("A", font_size=44).next_to(p2, UP, buff=0.15), MathTex("B", font_size=44).next_to(q2, UP, buff=0.15))
        self.play(FadeIn(p2), FadeIn(q2), FadeIn(l2))
        end = ValueTracker(0)
        ray = always_redraw(lambda: Line(p2.get_center(), p2.get_center() + RIGHT * end.get_value(),
                                         color=SECONDARY, stroke_width=6))
        self.add(ray)
        self.play(end.animate.set_value(9.5), run_time=2, rate_func=rush_into)
        rt = MathTex(r"[AB)", color=SECONDARY, font_size=52).move_to(RIGHT * 4.2 + rows[1] + DOWN * 0.6)
        self.play(Write(rt))

        # Line: both ways
        p3 = Dot(A + rows[2], radius=0.12, color=TEXT_COLOR)
        q3 = Dot(B + rows[2], radius=0.12, color=TEXT_COLOR)
        l3 = VGroup(MathTex("A", font_size=44).next_to(p3, UP, buff=0.15), MathTex("B", font_size=44).next_to(q3, UP, buff=0.15))
        self.play(FadeIn(p3), FadeIn(q3), FadeIn(l3))
        s = ValueTracker(0)
        line = always_redraw(lambda: Line(p3.get_center() + LEFT * s.get_value() * 0.4,
                                          p3.get_center() + RIGHT * (2.4 + s.get_value()), color=ACCENT, stroke_width=6))
        self.add(line)
        self.play(s.animate.set_value(9), run_time=2, rate_func=rush_into)
        lt = MathTex("AB", color=ACCENT, font_size=52).move_to(RIGHT * 4.2 + rows[2] + DOWN * 0.6)
        self.play(Write(lt))
        self.wait(2)
