from manim import *

from shared.style import *


class FixedDistanceTrace(Scene):
    """A point stays at distance 3 from (1; 0) as it moves; its trace is the circle (x − 1)² + y² = 9."""

    def construct(self):
        plane = NumberPlane(x_range=[-3, 5, 1], y_range=[-4, 4, 1], x_length=7, y_length=7,
                            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.3},
                            axis_config={"color": TEXT_COLOR}).to_edge(LEFT, buff=0.5)
        self.play(Create(plane))
        C = plane.c2p(1, 0)
        cd = Dot(C, color=ACCENT, radius=0.1)
        cl = MathTex(r"(1;\,0)", color=ACCENT, font_size=32).next_to(cd, DOWN, buff=0.15)
        self.play(FadeIn(cd), FadeIn(cl))
        R = 3
        t = ValueTracker(0.0)
        P = lambda: plane.c2p(1 + R * np.cos(t.get_value()), R * np.sin(t.get_value()))
        radius = always_redraw(lambda: Line(C, P(), color=SECONDARY, stroke_width=5))
        dot = always_redraw(lambda: Dot(P(), color=PRIMARY, radius=0.12))
        legs = always_redraw(lambda: VGroup(
            DashedLine(C, plane.c2p(1 + R * np.cos(t.get_value()), 0), color=MUTED),
            DashedLine(plane.c2p(1 + R * np.cos(t.get_value()), 0), P(), color=MUTED)))
        trace = TracedPath(lambda: dot.get_center(), stroke_color=PRIMARY, stroke_width=5)
        self.add(trace, legs, radius, dot)
        rl = MathTex("r = 3", color=SECONDARY, font_size=40).next_to(plane, RIGHT, buff=0.5).to_edge(UP, buff=0.8)
        self.play(Write(rl))

        def readout():
            x = 1 + R * np.cos(t.get_value())
            y = R * np.sin(t.get_value())
            f = lambda v: f"{v:.1f}".replace(".", "{,}").replace("-0{,}0", "0{,}0")
            return MathTex(rf"({f(x)} - 1)^2 + ({f(y)})^2 = 9", font_size=36).next_to(rl, DOWN, buff=0.5).align_to(rl, LEFT)

        ro = always_redraw(readout)
        self.add(ro)
        self.play(t.animate.set_value(TAU), run_time=6, rate_func=linear)
        ro.clear_updaters()
        res = MathTex(r"(x - 1)^2 + y^2 = 9", font_size=48, color=PRIMARY).move_to(ro, aligned_edge=LEFT)
        gen = MathTex(r"(x - a)^2 + (y - b)^2 = r^2", font_size=40, color=TEXT_COLOR).next_to(res, DOWN, buff=0.6).align_to(rl, LEFT)
        self.play(ReplacementTransform(ro, res))
        self.play(Write(gen))
        self.wait(2)
