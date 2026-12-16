from manim import *

from shared.style import *


class CircleUnrollsToWave(Scene):
    """A point goes round the unit circle; its height, carried to the right, draws the sine wave."""

    def construct(self):
        R = 1.4
        C = np.array([-4.8, -0.2, 0])
        circle = Circle(radius=R, color=TEXT_COLOR, stroke_width=4).move_to(C)
        cross = VGroup(Line(C + LEFT * (R + 0.3), C + RIGHT * (R + 0.3), color=MUTED, stroke_width=2),
                       Line(C + DOWN * (R + 0.3), C + UP * (R + 0.3), color=MUTED, stroke_width=2))
        axes = Axes(x_range=[0, TAU + 0.3, PI / 2], y_range=[-1.3, 1.3, 1], x_length=(TAU + 0.3) * 1.25,
                    y_length=2.6 * R, tips=False, axis_config={"color": MUTED})
        axes.shift(C - axes.c2p(0, 0) + RIGHT * 2.4)
        xl = VGroup(*[MathTex(s, font_size=30, color=MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.2)
                      for v, s in [(PI / 2, r"\tfrac{\pi}{2}"), (PI, r"\pi"), (3 * PI / 2, r"\tfrac{3\pi}{2}"), (TAU, r"2\pi")]])
        yl = VGroup(MathTex("1", font_size=30, color=MUTED).next_to(axes.c2p(0, 1), LEFT, buff=0.15),
                    MathTex("-1", font_size=30, color=MUTED).next_to(axes.c2p(0, -1), LEFT, buff=0.15))
        self.play(Create(circle), Create(cross), Create(axes), FadeIn(xl), FadeIn(yl))

        t = ValueTracker(0.0)
        P = lambda: C + R * np.array([np.cos(t.get_value()), np.sin(t.get_value()), 0])
        G = lambda: axes.c2p(t.get_value(), np.sin(t.get_value()))

        radius = always_redraw(lambda: Line(C, P(), color=TEXT_COLOR, stroke_width=3))
        height = always_redraw(lambda: Line(np.array([P()[0], C[1], 0]), P(), color=SECONDARY, stroke_width=6))
        link = always_redraw(lambda: DashedLine(P(), G(), color=MUTED, stroke_width=2))
        dot = always_redraw(lambda: Dot(P(), color=ACCENT, radius=0.1))
        gdot = always_redraw(lambda: Dot(G(), color=SECONDARY, radius=0.1))
        arc = always_redraw(lambda: Arc(radius=0.45, start_angle=0, angle=max(t.get_value() % TAU, 1e-3), arc_center=C,
                                        color=ACCENT, stroke_width=4))
        wave = always_redraw(lambda: axes.plot(np.sin, x_range=[0, max(t.get_value(), 0.01)], color=SECONDARY, stroke_width=5))
        self.add(radius, height, link, arc, wave, dot, gdot)
        self.play(t.animate.set_value(TAU), run_time=7, rate_func=linear)

        sin_lab = MathTex(r"y = \sin x", color=SECONDARY, font_size=BODY_SIZE + 4).next_to(axes.c2p(3 * PI / 2, -1), DOWN, buff=0.35)
        self.play(Write(sin_lab))
        cos_wave = axes.plot(np.cos, x_range=[0, TAU], color=PRIMARY, stroke_width=4)
        cos_wave = DashedVMobject(cos_wave, num_dashes=60)
        cos_lab = MathTex(r"y = \cos x", color=PRIMARY, font_size=BODY_SIZE + 4).next_to(axes.c2p(TAU, 1), UP, buff=0.35)
        self.play(Create(cos_wave), Write(cos_lab), run_time=2)
        shift = Arrow(axes.c2p(0, 1.15), axes.c2p(PI / 2, 1.15), buff=0, color=ACCENT, stroke_width=4,
                      max_tip_length_to_length_ratio=0.15)
        shift_lab = MathTex(r"\tfrac{\pi}{2}", color=ACCENT, font_size=32).next_to(shift, UP, buff=0.05)
        self.play(GrowArrow(shift), FadeIn(shift_lab))
        self.wait(2)
