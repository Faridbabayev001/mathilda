from manim import *

from shared.style import *


class RegularPolygons(Scene):
    """The n solutions of z^n = 1 split the unit circle evenly into a regular n-gon; powers of omega step around."""

    def construct(self):
        R = 2.6
        c = LEFT * 2.8 + DOWN * 0.2
        axes = VGroup(Line(c + LEFT * 3.2, c + RIGHT * 3.2, color=MUTED, stroke_width=2),
                      Line(c + DOWN * 3.2, c + UP * 3.2, color=MUTED, stroke_width=2))
        circle = Circle(radius=R, color=MUTED, stroke_width=3).move_to(c)
        one = MathTex("1", font_size=30).next_to(c + RIGHT * R, DR, buff=0.08)
        self.play(Create(axes), Create(circle), FadeIn(one))

        def pts(n):
            return [c + R * np.array([np.cos(TAU * k / n), np.sin(TAU * k / n), 0]) for k in range(n)]

        def figure(n):
            poly = Polygon(*pts(n), color=PRIMARY, stroke_width=4, fill_opacity=0.15)
            dots = VGroup(*[Dot(p, color=ACCENT, radius=0.11) for p in pts(n)])
            return VGroup(poly, dots)

        def eq(n):
            return MathTex(f"z^{{{n}}} = 1", font_size=60, color=ACCENT).move_to(RIGHT * 3.6 + UP * 2.6)

        n0 = 3
        fig, e = figure(n0), eq(n0)
        self.play(Create(fig[0]), LaggedStart(*[FadeIn(d, scale=2) for d in fig[1]], lag_ratio=0.2), Write(e))
        self.wait(0.3)
        for n in (4, 5, 6, 8):
            self.play(Transform(fig, figure(n)), Transform(e, eq(n)), run_time=0.9)
            self.wait(0.3)

        # n = 6: powers of omega
        self.play(Transform(fig, figure(6)), Transform(e, eq(6)), run_time=1)
        roots = pts(6)
        omega = MathTex(r"\omega = \cos 60^\circ + i\sin 60^\circ", font_size=36, color=HIGHLIGHT).next_to(e, DOWN, buff=0.5)
        wl = MathTex(r"\omega", font_size=34, color=HIGHLIGHT).next_to(roots[1], UR, buff=0.08)
        arc = Arc(radius=0.7, start_angle=0, angle=PI / 3, arc_center=c, color=HIGHLIGHT, stroke_width=4)
        ang = MathTex(r"\tfrac{360^\circ}{6}", font_size=30, color=HIGHLIGHT).move_to(c + 1.1 * np.array([np.cos(PI / 6), np.sin(PI / 6), 0]))
        self.play(Write(omega), Write(wl), Create(arc), Write(ang))

        arrow = Arrow(c, roots[1], buff=0, color=HIGHLIGHT, stroke_width=6)
        self.play(GrowArrow(arrow))
        powers = VGroup()
        labels = [r"\omega^2", r"\omega^3 = -1", r"\omega^4", r"\omega^5", r"\omega^6 = 1"]
        dirs = [UL, LEFT, DL, DR, DR]
        for k in range(2, 7):
            p = roots[k % 6]
            lab = MathTex(labels[k - 2], font_size=32, color=HIGHLIGHT).next_to(p, dirs[k - 2], buff=0.15)
            if k == 3:
                lab.shift(UP * 0.3)
            self.play(Rotate(arrow, PI / 3, about_point=c), FadeIn(lab), run_time=0.6)
            powers.add(lab)
        s = MathTex(r"1 + \omega + \omega^2 + \dots + \omega^5 = 0", font_size=36).next_to(omega, DOWN, buff=0.6)
        self.play(Write(s), FadeOut(one))
        self.wait(1.2)
