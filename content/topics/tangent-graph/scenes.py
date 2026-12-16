from manim import *

from shared.style import *

LIM = 1.13  # largest |θ| shown on the circle (tan ≈ 2,1)


class SlopeAndAsymptotes(Scene):
    """The radius is extended to the tangent line x = 1; the height where it lands is tan θ, traced as a graph."""

    def construct(self):
        R = 1.15
        C = np.array([-4.7, 0, 0])
        circle = Circle(radius=R, color=TEXT_COLOR, stroke_width=4).move_to(C)
        haxis = Line(C + LEFT * (R + 0.3), C + RIGHT * (R + 0.6), color=MUTED, stroke_width=2)
        tline = Line(C + RIGHT * R + DOWN * 3.6, C + RIGHT * R + UP * 3.6, color=MUTED, stroke_width=3)
        axes = Axes(x_range=[-4.9, 4.9, PI / 2], y_range=[-2.9, 2.9, 1], x_length=9.8 * 0.78, y_length=5.8 * R,
                    tips=False, axis_config={"color": MUTED}).move_to(RIGHT * 2.75)
        xl = VGroup(*[MathTex(s, font_size=28, color=MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.15).shift(RIGHT * 0.22)
                      for v, s in [(-PI, r"-\pi"), (PI, r"\pi")]])
        self.play(Create(circle), Create(haxis), Create(tline), Create(axes), FadeIn(xl))

        t = ValueTracker(0.0)
        P = lambda: C + R * np.array([np.cos(t.get_value()), np.sin(t.get_value()), 0])
        T = lambda: C + R * np.array([1, np.tan(t.get_value()), 0])
        G = lambda: axes.c2p(t.get_value(), np.tan(t.get_value()))

        ray = always_redraw(lambda: Line(C, T(), color=TEXT_COLOR, stroke_width=3))
        tan_seg = always_redraw(lambda: Line(C + RIGHT * R, T(), color=ACCENT, stroke_width=8))
        dot = always_redraw(lambda: Dot(P(), color=PRIMARY, radius=0.1))
        tdot = always_redraw(lambda: Dot(T(), color=ACCENT, radius=0.1))
        link = always_redraw(lambda: DashedLine(T(), G(), color=MUTED, stroke_width=2))
        gdot = always_redraw(lambda: Dot(G(), color=ACCENT, radius=0.1))
        self.play(FadeIn(ray), FadeIn(dot), FadeIn(tdot))
        self.add(tan_seg, dot, tdot)

        formula = MathTex(r"y = \frac{\sin x}{\cos x}", color=ACCENT, font_size=BODY_SIZE + 4).to_corner(UL, buff=0.5)
        self.play(Write(formula))
        self.play(t.animate.set_value(-LIM), run_time=1.2)
        self.add(link, gdot)
        wave = always_redraw(lambda: axes.plot(np.tan, x_range=[-LIM, max(t.get_value(), -LIM + 0.01)], color=ACCENT, stroke_width=5))
        self.add(wave)
        self.play(t.animate.set_value(LIM), run_time=5, rate_func=linear)
        self.remove(link, gdot)

        # Asymptotes: as x → ±π/2 the radius becomes parallel to the tangent line and never reaches it
        asym = VGroup(*[DashedLine(axes.c2p(v, -2.9), axes.c2p(v, 2.9), color=HIGHLIGHT, stroke_width=3)
                        for v in (-3 * PI / 2, -PI / 2, PI / 2, 3 * PI / 2)])
        alab = MathTex(r"x = \tfrac{\pi}{2}", color=HIGHLIGHT, font_size=32).next_to(asym[2], RIGHT, buff=0.1).shift(DOWN * 2.6)
        self.play(t.animate.set_value(1.45), run_time=1.2)
        self.play(Create(asym), Write(alab))
        self.play(t.animate.set_value(LIM), run_time=0.8)

        others = VGroup(*[axes.plot(np.tan, x_range=[k * PI - LIM, k * PI + LIM], color=ACCENT, stroke_width=5) for k in (-1, 1)])
        period = DoubleArrow(axes.c2p(-PI / 2, -2.6), axes.c2p(PI / 2, -2.6), buff=0, color=SECONDARY, stroke_width=4,
                             tip_length=0.2)
        plab = MathTex(r"\pi", color=SECONDARY, font_size=36).next_to(period, UP, buff=0.08)
        self.play(Create(others), run_time=1.5)
        self.play(GrowFromCenter(period), FadeIn(plab))
        self.wait(2)
