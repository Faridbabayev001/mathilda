from manim import *

from shared.style import *


class FoldOnAxis(Scene):
    """An isosceles triangle folds along its axis; the two halves coincide, so the base angles are equal."""

    def construct(self):
        A, B, C = np.array([-2.4, -2.0, 0]), np.array([2.4, -2.0, 0]), np.array([0, 2.6, 0])
        H = (A + B) / 2
        left = Polygon(A, H, C, color=PRIMARY, fill_opacity=0.5, stroke_width=5).shift(LEFT * 2)
        right = Polygon(H, B, C, color=SECONDARY, fill_opacity=0.5, stroke_width=5).shift(LEFT * 2)
        self.play(FadeIn(left), FadeIn(right))
        s = LEFT * 2
        ml = Line(A + s, C + s).get_center()
        mr = Line(B + s, C + s).get_center()
        ticks = VGroup(*[Line(UP * 0.18, DOWN * 0.18, color=TEXT_COLOR, stroke_width=5).rotate(ang).move_to(p)
                         for p, ang in ((ml, -0.48), (mr, 0.48))])
        self.play(Create(ticks))
        axis = DashedLine(C + s + UP * 0.1, H + s + DOWN * 0.1, color=ACCENT)
        self.play(Create(axis))

        a1 = Sector(radius=0.7, start_angle=0, angle=np.arctan2(C[1] - A[1], C[0] - A[0]), arc_center=A + s,
                    color=PRIMARY, fill_opacity=0.9, stroke_width=0)
        a2 = Sector(radius=0.7, start_angle=PI - np.arctan2(C[1] - A[1], C[0] - A[0]), angle=np.arctan2(C[1] - A[1], C[0] - A[0]),
                    arc_center=B + s, color=SECONDARY, fill_opacity=0.9, stroke_width=0)
        self.play(FadeIn(a1), FadeIn(a2))

        # Fold the left half over the axis (a 3D flip about the vertical line)
        half = VGroup(left, a1, ticks[0])
        self.play(Rotate(half, PI, axis=UP, about_point=H + s), run_time=2)
        self.play(Indicate(VGroup(right, a2), color=ACCENT, scale_factor=1.04))
        self.play(Rotate(half, -PI, axis=UP, about_point=H + s), run_time=1.5)
        right_angle = RightAngle(Line(H + s, B + s), Line(H + s, C + s), length=0.35, color=ACCENT)
        self.play(Create(right_angle))

        facts = VGroup(
            MathTex(r"AC = BC", font_size=48),
            MathTex(r"\angle A = \angle B", font_size=48, color=PRIMARY),
            MathTex(r"CH \perp AB,\;\; AH = HB", font_size=40, color=ACCENT),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 3.9 + UP * 0.6)
        letters = VGroup(MathTex("A").next_to(A + s, DL, buff=0.1), MathTex("B").next_to(B + s, DR, buff=0.1),
                         MathTex("C").next_to(C + s, UP, buff=0.2), MathTex("H").next_to(H + s, DOWN, buff=0.15).shift(LEFT * 0.3))
        self.play(FadeIn(letters))
        self.play(LaggedStart(*[Write(f) for f in facts], lag_ratio=0.5))
        self.wait(2)
