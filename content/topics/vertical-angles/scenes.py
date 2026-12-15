from manim import *

from shared.style import *


class CrossingLines(Scene):
    """Two crossing lines make four angles: neighbours sum to 180°, opposite ones are equal, whatever the tilt."""

    def construct(self):
        O = LEFT * 2.0
        t = ValueTracker(40)
        L = 3.6
        line1 = Line(O + LEFT * L, O + RIGHT * L, color=TEXT_COLOR, stroke_width=5)
        line2 = always_redraw(lambda: Line(O - L * self.dir(t.get_value()), O + L * self.dir(t.get_value()), color=TEXT_COLOR, stroke_width=5))
        self.play(Create(line1), Create(line2))

        def arcs():
            a = t.get_value() * DEGREES
            return VGroup(
                Arc(0.7, 0, a, arc_center=O, color=PRIMARY, stroke_width=7),
                Arc(0.7, PI, a, arc_center=O, color=PRIMARY, stroke_width=7),
                Arc(0.55, a, PI - a, arc_center=O, color=SECONDARY, stroke_width=7),
                Arc(0.55, PI + a, PI - a, arc_center=O, color=SECONDARY, stroke_width=7),
            )

        A = always_redraw(arcs)
        self.play(Create(A))

        def labels():
            a = t.get_value()
            return VGroup(
                MathTex(rf"\alpha = {round(a)}^\circ", color=PRIMARY, font_size=48),
                MathTex(rf"\beta = {180 - round(a)}^\circ", color=SECONDARY, font_size=48),
                MathTex(r"\alpha + \beta = 180^\circ", font_size=44),
            ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 4.3 + UP * 1.4)

        lab = always_redraw(labels)
        self.play(FadeIn(lab))
        # Opposite angles light up in pairs
        self.play(Indicate(A[0], color=PRIMARY, scale_factor=1.15), run_time=0.8)
        self.wait(0.3)
        for v in (70, 25, 55):
            self.play(t.animate.set_value(v), run_time=1.6)
            self.wait(0.4)
        self.wait(1.5)

    @staticmethod
    def dir(deg):
        return np.array([np.cos(deg * DEGREES), np.sin(deg * DEGREES), 0])
