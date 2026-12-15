from manim import *

from shared.style import *


class RotatingRay(Scene):
    """A ray turns about its endpoint; the angle grows through acute, right, obtuse and straight."""

    def construct(self):
        O = DOWN * 1.6 + LEFT * 2.0
        R = 3.2
        base = Line(O, O + RIGHT * R, color=TEXT_COLOR, stroke_width=5)
        vertex = Dot(O, radius=0.1, color=TEXT_COLOR)
        self.play(Create(base), FadeIn(vertex))
        t = ValueTracker(1)  # degrees
        arm = always_redraw(lambda: Line(O, O + R * np.array([np.cos(t.get_value() * DEGREES), np.sin(t.get_value() * DEGREES), 0]),
                                         color=PRIMARY, stroke_width=5))

        def arc():
            a = t.get_value()
            if abs(a - 90) < 0.5:
                return RightAngle(base, arm, length=0.45, color=ACCENT, stroke_width=4)
            return Arc(radius=0.8, start_angle=0, angle=a * DEGREES, arc_center=O, color=ACCENT, stroke_width=5)

        ang = always_redraw(arc)
        num = always_redraw(lambda: MathTex(rf"{round(t.get_value())}^\circ", color=ACCENT, font_size=TITLE_SIZE)
                            .move_to(RIGHT * 4.3 + UP * 2.4))
        self.add(arm, ang, num)
        kinds = [(50, r"0^\circ < \alpha < 90^\circ", SECONDARY), (90, r"\alpha = 90^\circ", ACCENT),
                 (135, r"90^\circ < \alpha < 180^\circ", HIGHLIGHT), (180, r"\alpha = 180^\circ", PRIMARY)]
        shown = VGroup()
        for deg, tex, color in kinds:
            self.play(t.animate.set_value(deg), run_time=1.6)
            lab = MathTex(tex, color=color, font_size=40)
            if shown:
                lab.next_to(shown[-1], DOWN, buff=0.35, aligned_edge=LEFT)
            else:
                lab.move_to(RIGHT * 4.0 + UP * 1.2)
            self.play(FadeIn(lab, shift=LEFT * 0.2), run_time=0.5)
            shown.add(lab)
            self.wait(0.5)
        self.wait(1.5)
