from manim import *

from shared.style import *


class RestrictAndReflect(Scene):
    """Keep only the piece of the sine wave on [−π/2, π/2], then reflect it across y = x to get arcsin."""

    def construct(self):
        axes = Axes(x_range=[-3.6, 3.6, 1], y_range=[-3.6, 3.6, 1], x_length=7.2, y_length=7.2, tips=False,
                    axis_config={"color": MUTED}).shift(LEFT * 2.6)
        wave = axes.plot(np.sin, x_range=[-3.6, 3.6], color=PRIMARY, stroke_width=5)
        lab_sin = MathTex(r"y = \sin x", color=PRIMARY, font_size=BODY_SIZE + 4).move_to(RIGHT * 4.0 + UP * 2.4)
        self.play(Create(axes), Create(wave), Write(lab_sin), run_time=2)

        # A horizontal line hits the full wave many times: no inverse
        test = DashedLine(axes.c2p(-3.6, 0.6), axes.c2p(3.6, 0.6), color=ACCENT, stroke_width=3)
        hits = VGroup(*[Dot(axes.c2p(x, 0.6), color=HIGHLIGHT, radius=0.09)
                        for x in (np.arcsin(0.6), PI - np.arcsin(0.6), -PI - np.arcsin(0.6))])
        self.play(Create(test), FadeIn(hits))
        self.wait(0.5)

        # Keep only [−π/2, π/2]: now each height is reached once
        piece = axes.plot_parametric_curve(lambda t: np.array([t, np.sin(t), 0]), t_range=[-PI / 2, PI / 2],
                                           color=SECONDARY, stroke_width=7)
        bounds = VGroup(*[DashedLine(axes.c2p(v, -1.2), axes.c2p(v, 1.2), color=MUTED, stroke_width=2) for v in (-PI / 2, PI / 2)])
        blabs = VGroup(MathTex(r"-\tfrac{\pi}{2}", font_size=28, color=MUTED).next_to(axes.c2p(-PI / 2, -1.2), DOWN, buff=0.1),
                       MathTex(r"\tfrac{\pi}{2}", font_size=28, color=MUTED).next_to(axes.c2p(PI / 2, -1.2), DOWN, buff=0.1))
        self.play(Create(bounds), FadeIn(blabs), Create(piece))
        self.play(wave.animate.set_stroke(opacity=0.25), FadeOut(hits[1:]), lab_sin.animate.set_color(SECONDARY))
        self.play(FadeOut(test), FadeOut(hits[0]))

        # Reflect across y = x
        diag = DashedLine(axes.c2p(-3.6, -3.6), axes.c2p(3.6, 3.6), color=MUTED, stroke_width=3)
        lab_diag = MathTex("y = x", color=MUTED, font_size=32).next_to(axes.c2p(3.2, 3.2), RIGHT, buff=0.1)
        self.play(Create(diag), FadeIn(lab_diag))
        image = axes.plot_parametric_curve(lambda t: np.array([np.sin(t), t, 0]), t_range=[-PI / 2, PI / 2],
                                           color=ACCENT, stroke_width=7)
        self.play(TransformFromCopy(piece, image), run_time=2.2)
        ends = VGroup(Dot(axes.c2p(1, PI / 2), color=ACCENT), Dot(axes.c2p(-1, -PI / 2), color=ACCENT))
        elabs = VGroup(MathTex(r"(1;\,\tfrac{\pi}{2})", color=ACCENT, font_size=30).next_to(ends[0], RIGHT, buff=0.15),
                       MathTex(r"(-1;\,-\tfrac{\pi}{2})", color=ACCENT, font_size=30).next_to(ends[1], LEFT, buff=0.15))
        self.play(FadeIn(ends), FadeIn(elabs))

        lab_arc = MathTex(r"y = \arcsin x", color=ACCENT, font_size=BODY_SIZE + 4).next_to(lab_sin, DOWN, buff=0.5, aligned_edge=LEFT)
        dom = VGroup(MathTex(r"x \in [-1;\,1]", font_size=BODY_SIZE), MathTex(r"y \in [-\tfrac{\pi}{2};\,\tfrac{\pi}{2}]", font_size=BODY_SIZE))
        dom.arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(lab_arc, DOWN, buff=0.7, aligned_edge=LEFT)
        example = MathTex(r"\arcsin\tfrac12 = \tfrac{\pi}{6}", font_size=BODY_SIZE + 2, color=TEXT_COLOR).next_to(dom, DOWN, buff=0.7, aligned_edge=LEFT)
        self.play(Write(lab_arc))
        self.play(FadeIn(dom))
        self.play(Write(example))
        self.wait(2)
