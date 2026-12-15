from manim import *

from shared.style import *


def flag(color):
    pole = Line(DOWN * 1.0, UP * 1.0, color=color, stroke_width=6)
    cloth = Polygon(UP * 1.0, UP * 1.0 + RIGHT * 1.1 + DOWN * 0.3, UP * 0.4, color=color, fill_color=color, fill_opacity=0.7, stroke_width=4)
    return VGroup(pole, cloth)


class ThreeMotions(Scene):
    """One flag: translation by a vector, rotation about a point, reflection in a line. Shape and size never change."""

    def construct(self):
        plane = NumberPlane(x_range=[-7, 7, 1], y_range=[-4, 4, 1],
                            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.25}, axis_config={"stroke_opacity": 0})
        self.add(plane)
        f = flag(PRIMARY).move_to(LEFT * 4.5 + UP * 1.2)
        self.play(FadeIn(f))

        # Translation
        v = Arrow(f.get_center(), f.get_center() + RIGHT * 3 + DOWN * 1, buff=0, color=SECONDARY, stroke_width=5)
        t = f.copy().set_color(SECONDARY)
        self.play(GrowArrow(v))
        self.play(t.animate.shift(RIGHT * 3 + DOWN * 1), run_time=1.3)
        self.wait(0.4)

        # Rotation about a point
        O = np.array([0.5, -1.2, 0])
        od = Dot(O, color=ACCENT, radius=0.1)
        r = t.copy().set_color(ACCENT)
        self.play(FadeIn(od))
        arc = Arc(radius=0.7, start_angle=PI, angle=-PI / 2, arc_center=O, color=ACCENT, stroke_width=4).add_tip(tip_length=0.18)
        self.play(Rotate(r, -PI / 2, about_point=O), Create(arc), run_time=1.5)
        self.wait(0.4)

        # Reflection in a line
        x0 = 3.6
        mirror = DashedLine(np.array([x0, -3.6, 0]), np.array([x0, 3.6, 0]), color=HIGHLIGHT)
        self.play(Create(mirror))
        m = r.copy().set_color(HIGHLIGHT)
        self.play(m.animate.apply_matrix([[-1, 0], [0, 1]], about_point=np.array([x0, 0, 0])), run_time=1.5)
        self.wait(2)
