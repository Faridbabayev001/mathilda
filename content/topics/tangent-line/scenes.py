from manim import *

from shared.style import *

f = lambda x: x ** 3 / 3 - x + 1
df = lambda x: x ** 2 - 1
A = 1.5


class ZoomIn(MovingCameraScene):
    """Zooming in on a point, the curve becomes indistinguishable from its tangent line."""

    def construct(self):
        axes = Axes(x_range=[-3, 3, 1], y_range=[-1.5, 4, 1], x_length=8.5, y_length=6.5, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 26}).shift(LEFT * 2.2)
        graph = axes.plot(f, x_range=[-2.8, 2.9], color=PRIMARY, stroke_width=5)
        self.play(Create(axes), Create(graph), run_time=2)

        P = axes.c2p(A, f(A))
        k = df(A)
        tl = lambda x: f(A) + k * (x - A)
        tangent = axes.plot(tl, x_range=[A - 1.6, A + 1.15], color=ACCENT, stroke_width=4)
        dot = Dot(P, color=ACCENT, radius=0.09)
        self.play(FadeIn(dot), Create(tangent))

        # Zoom in: the curve straightens out along the tangent. Stroke widths follow the camera
        # (otherwise the lines would swell into wide bands), and the zoom is exponential so it feels steady.
        frame = self.camera.frame
        W0, C0 = frame.width, frame.get_center()
        Z = 0.01
        z = ValueTracker(0.0)

        def follow(_):
            s = Z ** z.get_value()
            frame.set_width(W0 * s).move_to(C0 + (P - C0) * (1 - s) / (1 - Z))
            graph.set_stroke(width=5 * s)
            tangent.set_stroke(width=4 * s)
            dot.set_width(0.18 * s).move_to(P)

        # The updater sits on a group of everything on screen: the frame itself is not a scene mobject, and
        # objects without updaters would be frozen into a static background drawn with the old camera.
        world = VGroup(axes, graph, tangent, dot)
        self.add(world)
        world.add_updater(follow)
        self.play(z.animate.set_value(1), run_time=3.5, rate_func=smooth)
        self.wait(1)
        self.play(z.animate.set_value(0), run_time=2, rate_func=smooth)
        world.remove_updater(follow)

        eq = VGroup(MathTex(r"y = f(a) + f'(a)\,(x - a)", font_size=BODY_SIZE + 2),
                    MathTex(r"f(x) = \tfrac13 x^3 - x + 1", color=PRIMARY, font_size=36),
                    MathTex(r"a = 1{,}5:\quad f'(a) = 1{,}25", font_size=36),
                    MathTex(r"y = 1{,}25x - 1{,}25", color=ACCENT, font_size=BODY_SIZE + 2))
        eq.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 4.3 + UP * 1.0)
        for e in eq:
            self.play(Write(e), run_time=0.9)
        self.wait(2)
