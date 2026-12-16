from manim import *

from shared.style import *

L = 4.0
f = lambda x: np.sqrt(x)
K = 1.1  # scene units per unit


class SpinIntoSolid(ThreeDScene):
    """The curve y = √x spins around the x-axis into a solid; one thin slice is a disc of area π f(x)²."""

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-95 * DEGREES, zoom=0.9)
        shift = LEFT * L * K / 2
        x_axis = Line(shift + LEFT * 0.4, shift + RIGHT * (L * K + 0.6), color=MUTED, stroke_width=3)
        curve = ParametricFunction(lambda t: shift + np.array([t * K, 0, f(t) * K]), t_range=[0, L], color=PRIMARY, stroke_width=6)
        self.play(Create(x_axis), Create(curve))

        ang = ValueTracker(0.01)

        def solid():
            a = ang.get_value()
            # u starts just above 0: a ring of zero radius breaks the shading
            s = Surface(lambda u, v: shift + np.array([u * K, -f(u) * K * np.sin(v), f(u) * K * np.cos(v)]),
                        u_range=[0.02, L], v_range=[0, a], resolution=(12, 24), fill_opacity=0.35, stroke_width=0.3,
                        stroke_color=BG_COLOR, checkerboard_colors=[PRIMARY, PRIMARY])
            return s

        sol = always_redraw(solid)
        self.add(sol)
        self.play(ang.animate.set_value(TAU), run_time=4, rate_func=smooth)
        self.begin_ambient_camera_rotation(rate=0.07)

        x0 = 2.5
        disc = Cylinder(radius=f(x0) * K, height=0.12, direction=RIGHT, resolution=(1, 32), fill_color=ACCENT,
                        fill_opacity=0.95, stroke_width=0, show_ends=True).move_to(shift + RIGHT * x0 * K)
        radius = Line(shift + RIGHT * x0 * K, shift + np.array([x0 * K, 0, f(x0) * K]), color=HIGHLIGHT, stroke_width=6)
        self.play(FadeIn(disc), Create(radius))

        eqs = VGroup(MathTex(r"dV = \pi f(x)^2\,dx", font_size=BODY_SIZE + 2),
                     MathTex(r"V = \pi \int_0^4 x\,dx = 8\pi", color=ACCENT, font_size=BODY_SIZE + 2))
        eqs.arrange(DOWN, buff=0.4, aligned_edge=LEFT).to_corner(UL, buff=0.5)
        lab = MathTex(r"y = \sqrt{x}", color=PRIMARY, font_size=BODY_SIZE).to_corner(UR, buff=0.5)
        self.add_fixed_in_frame_mobjects(lab)
        self.play(Write(lab))
        for e in eqs:
            self.add_fixed_in_frame_mobjects(e)
            self.play(Write(e))
        self.wait(3)
        self.stop_ambient_camera_rotation()
