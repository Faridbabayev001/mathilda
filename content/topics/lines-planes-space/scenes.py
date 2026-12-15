from manim import *

from shared.style import *


class RotatingView(ThreeDScene):
    """A plane with a line lying in it, a parallel line above it, a perpendicular line through it and a skew pair."""

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES, zoom=0.8)
        plane = Surface(lambda u, v: np.array([u, v, 0]), u_range=[-3, 3], v_range=[-2.4, 2.4], resolution=(1, 1),
                        fill_color=MUTED, fill_opacity=0.35, stroke_color=TEXT_COLOR, stroke_width=1, checkerboard_colors=False)
        plane.set_fill(MUTED, 0.35)
        self.play(FadeIn(plane))

        c = Line3D(np.array([-2.6, -1.6, 0]), np.array([2.6, -1.6, 0]), color=SECONDARY, thickness=0.03)    # in the plane
        b = Line3D(np.array([-2.6, 1.0, 1.6]), np.array([2.6, 1.0, 1.6]), color=PRIMARY, thickness=0.03)    # parallel
        a = Line3D(np.array([1.0, 0.4, -2.0]), np.array([1.0, 0.4, 2.4]), color=HIGHLIGHT, thickness=0.03)  # perpendicular
        foot = Dot3D(np.array([1.0, 0.4, 0]), color=HIGHLIGHT, radius=0.08)
        self.play(Create(c))
        self.play(Create(b))
        self.play(Create(a), FadeIn(foot))
        legend = VGroup(MathTex(r"c \subset \alpha", color=SECONDARY, font_size=44),
                        MathTex(r"b \parallel \alpha", color=PRIMARY, font_size=44),
                        MathTex(r"a \perp \alpha", color=HIGHLIGHT, font_size=44),
                        MathTex(r"b,\ a:\ \text{skew}", font_size=1)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        legend = legend[:3]
        legend.to_corner(UL, buff=0.5)
        for m in legend:
            self.add_fixed_in_frame_mobjects(m)
        self.play(Write(legend))
        self.begin_ambient_camera_rotation(rate=0.25)
        self.wait(5)
        # a and b neither meet nor are parallel: skew lines
        self.play(a.animate.set_color(ACCENT), b.animate.set_color(ACCENT), run_time=0.8)
        self.play(a.animate.set_color(HIGHLIGHT), b.animate.set_color(PRIMARY), run_time=0.8)
        self.wait(2)
        self.stop_ambient_camera_rotation()
