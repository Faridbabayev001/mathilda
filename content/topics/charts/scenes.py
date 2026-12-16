from manim import *

from shared.style import *

VALUES = [5, 3, 8, 4]
COLORS = [PRIMARY, SECONDARY, ACCENT, HIGHLIGHT]
TOTAL = sum(VALUES)


class SameDataThreeWays(Scene):
    """The same four numbers as a bar chart, a pie chart (shares of 20) and a line chart."""

    def construct(self):
        axes = Axes(x_range=[0, 5, 1], y_range=[0, 9, 1], x_length=7, y_length=5.5, tips=False,
                    axis_config={"color": MUTED},
                    y_axis_config={"include_numbers": True, "font_size": 26}).shift(LEFT * 2.2 + DOWN * 0.3)
        self.play(Create(axes))
        bars = VGroup(*[Rectangle(width=1.0, height=axes.y_axis.unit_size * v, stroke_width=0, fill_color=c, fill_opacity=0.9)
                        .move_to(axes.c2p(i + 1, 0), aligned_edge=DOWN) for i, (v, c) in enumerate(zip(VALUES, COLORS))])
        nums = VGroup(*[MathTex(str(v), color=c, font_size=36).next_to(b, UP, buff=0.12) for v, b, c in zip(VALUES, bars, COLORS)])
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2), run_time=1.6)
        self.play(FadeIn(nums))
        total = MathTex(r"5 + 3 + 8 + 4 = 20", font_size=40).move_to(RIGHT * 4.3 + UP * 2.6)
        self.play(Write(total))
        self.wait(0.6)

        # Pie: each value is a share of the whole circle
        C = RIGHT * 3.9 + DOWN * 0.6
        R = 2.0
        sectors, labels, start = VGroup(), VGroup(), PI / 2
        for v, c in zip(VALUES, COLORS):
            ang = TAU * v / TOTAL
            sectors.add(Sector(radius=R, start_angle=start, angle=-ang, arc_center=C, fill_color=c, fill_opacity=0.9,
                               stroke_color=BG_COLOR, stroke_width=3))
            mid = start - ang / 2
            labels.add(MathTex(rf"{v * 100 // TOTAL}\%", color=BG_COLOR, font_size=30).move_to(C + 0.62 * R * np.array([np.cos(mid), np.sin(mid), 0])))
            start -= ang
        self.play(*[TransformFromCopy(b, s) for b, s in zip(bars, sectors)], run_time=2)
        self.play(FadeIn(labels))
        self.wait(1)

        # Line chart over the bars
        pts = [axes.c2p(i + 1, v) for i, v in enumerate(VALUES)]
        poly = VMobject(color=TEXT_COLOR, stroke_width=5).set_points_as_corners(pts)
        marks = VGroup(*[Dot(p, color=c, radius=0.11) for p, c in zip(pts, COLORS)])
        self.play(bars.animate.set_fill(opacity=0.25), nums.animate.shift(UP * 0.25))
        self.play(Create(poly), FadeIn(marks), run_time=1.6)
        self.wait(2)
