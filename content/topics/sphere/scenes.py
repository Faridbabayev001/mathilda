from manim import *

from shared.style import *

R = 1.8


class SphereInCylinder(ThreeDScene):
    """Archimedes: a sphere fits snugly in a cylinder; its volume is 2/3 of the cylinder's, and so is its surface."""

    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-50 * DEGREES, zoom=1.0)
        cyl = Cylinder(radius=R, height=2 * R, direction=OUT, fill_color=SECONDARY, fill_opacity=0.18,
                       stroke_color=SECONDARY, stroke_width=0.5, resolution=(16, 32), show_ends=True)
        sph = Sphere(radius=R, resolution=(20, 40), fill_opacity=0.85)
        sph.set_color(PRIMARY)
        sph.set_stroke(BG_COLOR, 0.4)
        self.play(Create(cyl), run_time=1.5)
        self.play(FadeIn(sph), run_time=1.5)
        self.begin_ambient_camera_rotation(rate=0.2)

        rl = Line(ORIGIN, RIGHT * R, color=ACCENT, stroke_width=5)
        self.play(Create(rl))
        self.wait(1)
        lines = VGroup(
            MathTex(r"V_{\text{cyl}} = \pi r^2 \cdot 2r = 2\pi r^3", font_size=38, color=SECONDARY),
            MathTex(r"V = \tfrac{2}{3} \cdot 2\pi r^3 = \tfrac{4}{3}\pi r^3", font_size=42, color=PRIMARY),
            MathTex(r"S = 4\pi r^2", font_size=46, color=ACCENT),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).to_corner(UL, buff=0.5)
        for ln in lines:
            self.add_fixed_in_frame_mobjects(ln)
            self.play(Write(ln))
            self.wait(0.6)
        self.wait(3)
        self.stop_ambient_camera_rotation()
