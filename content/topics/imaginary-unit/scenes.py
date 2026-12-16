from manim import *

from shared.style import *


def make_plane(xr, yr, unit):
    return ComplexPlane(
        x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
        x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
        background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.35},
        axis_config={"stroke_color": TEXT_COLOR, "stroke_width": 2},
    )


class QuarterTurns(Scene):
    """Multiplying by -1 is a half turn; i is a quarter turn, so two quarter turns give i^2 = -1."""

    def construct(self):
        plane = make_plane((-2.5, 2.5), (-2.5, 2.5), 1.4).shift(LEFT * 3)
        o = plane.n2p(0)
        ticks = VGroup(
            MathTex("1", font_size=32).next_to(plane.n2p(1), DR, buff=0.1),
            MathTex("-1", font_size=32).next_to(plane.n2p(-1), DL, buff=0.1),
        )
        self.play(Create(plane), FadeIn(ticks))

        arrow = Arrow(o, plane.n2p(1), buff=0, color=ACCENT, stroke_width=7)
        self.play(GrowArrow(arrow))

        col = VGroup().move_to(RIGHT * 3.6 + UP * 2.4)

        def line(tex, color=TEXT_COLOR):
            m = MathTex(tex, font_size=42, color=color)
            if len(col):
                m.next_to(col[-1], DOWN, buff=0.4)
            else:
                m.move_to(UP * 2.4)
            m.set_x(3.6)
            col.add(m)
            return m

        # -1: half turn
        half = Arc(radius=0.6, start_angle=0, angle=PI, arc_center=o, color=SECONDARY, stroke_width=4)
        l1 = line(r"1 \cdot (-1) = -1", SECONDARY)
        self.play(Rotate(arrow, PI, about_point=o), Create(half), Write(l1), run_time=1.5)
        self.wait(0.4)
        self.play(Rotate(arrow, -PI, about_point=o), FadeOut(half), run_time=1)

        # i: quarter turn
        li = MathTex("i", font_size=36, color=HIGHLIGHT).next_to(plane.n2p(1j), UR, buff=0.1)
        lmi = MathTex("-i", font_size=36, color=HIGHLIGHT).next_to(plane.n2p(-1j), DR, buff=0.1)
        q1 = Arc(radius=0.6, start_angle=0, angle=PI / 2, arc_center=o, color=HIGHLIGHT, stroke_width=4)
        l2 = line(r"1 \cdot i = i", HIGHLIGHT)
        self.play(Rotate(arrow, PI / 2, about_point=o), Create(q1), Write(l2), FadeIn(li), run_time=1.5)
        q2 = Arc(radius=0.75, start_angle=PI / 2, angle=PI / 2, arc_center=o, color=HIGHLIGHT, stroke_width=4)
        l3 = line(r"i \cdot i = -1", HIGHLIGHT)
        self.play(Rotate(arrow, PI / 2, about_point=o), Create(q2), Write(l3), run_time=1.5)
        box = SurroundingRectangle(l3, color=ACCENT, buff=0.15)
        big = MathTex("i^2 = -1", font_size=56, color=ACCENT).next_to(l3, DOWN, buff=0.5).set_x(3.6)
        col.add(big)
        self.play(Create(box), Write(big))
        self.wait(0.6)

        # the cycle i, -1, -i, 1
        self.play(FadeOut(VGroup(l1, l2, l3, box)), FadeOut(q1), FadeOut(q2),
                  big.animate.move_to(RIGHT * 3.6 + UP * 2.4))
        powers = VGroup(
            MathTex("i^1 = i", font_size=40), MathTex("i^2 = -1", font_size=40),
            MathTex("i^3 = -i", font_size=40), MathTex("i^4 = 1", font_size=40),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(big, DOWN, buff=0.6)
        self.play(Rotate(arrow, -PI, about_point=o), FadeIn(lmi), run_time=0.8)
        targets = [1j, -1, -1j, 1]
        trail = VGroup()
        for k, (t, p) in enumerate(zip(targets, powers)):
            self.play(Rotate(arrow, PI / 2, about_point=o), Write(p), run_time=0.8)
            d = Dot(plane.n2p(t), color=HIGHLIGHT, radius=0.1)
            trail.add(d)
            self.add(d)
        sq = Polygon(*[plane.n2p(t) for t in targets], color=HIGHLIGHT, stroke_width=3)
        self.play(Create(sq))
        self.wait(1.5)
