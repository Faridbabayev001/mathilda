from manim import *

from shared.style import *


class UnrollCircle(Scene):
    """A circle of diameter 1 rolls along a line; one turn covers a bit more than 3 diameters: π."""

    def construct(self):
        d = 1.8
        r = d / 2
        y0 = -1.0
        x0 = -6.2
        ground = Line(np.array([x0 - 0.3, y0, 0]), np.array([x0 + 3.4 * d + 0.5, y0, 0]), color=MUTED, stroke_width=3)
        ticks = VGroup(*[VGroup(Line(UP * 0.12, DOWN * 0.12, color=TEXT_COLOR, stroke_width=3).move_to([x0 + k * d, y0, 0]),
                                MathTex(str(k), font_size=32, color=MUTED).move_to([x0 + k * d, y0 - 0.4, 0])) for k in range(4)])
        self.play(Create(ground), FadeIn(ticks))

        t = ValueTracker(0)  # distance rolled
        circ = always_redraw(lambda: Circle(radius=r, color=PRIMARY, stroke_width=5).move_to([x0 + t.get_value(), y0 + r, 0]))
        # The diameter, turning with the circle
        diam = always_redraw(lambda: Line(
            np.array([x0 + t.get_value(), y0 + r, 0]) + r * np.array([np.sin(t.get_value() / r), np.cos(t.get_value() / r), 0]) * -1 * -1,
            np.array([x0 + t.get_value(), y0 + r, 0]) - r * np.array([np.sin(t.get_value() / r), np.cos(t.get_value() / r), 0]),
            color=ACCENT, stroke_width=4))
        # The trace of the unrolled rim
        trace = always_redraw(lambda: Line(np.array([x0, y0, 0]), np.array([x0 + t.get_value() + 1e-4, y0, 0]), color=PRIMARY, stroke_width=8))
        dot = always_redraw(lambda: Dot(np.array([x0 + t.get_value(), y0 + r, 0]) - r * np.array([np.sin(t.get_value() / r), np.cos(t.get_value() / r), 0]),
                                        radius=0.09, color=HIGHLIGHT))
        self.play(Create(circ), Create(diam), FadeIn(dot))
        dl = MathTex("d = 1", color=ACCENT, font_size=40).move_to([x0, y0 + d + 0.5, 0])
        self.play(Write(dl))
        self.add(trace)
        self.play(t.animate.set_value(PI * d), run_time=4, rate_func=linear)
        mark = Line([x0 + PI * d, y0 + 0.3, 0], [x0 + PI * d, y0 - 0.3, 0], color=HIGHLIGHT, stroke_width=5)
        pl = MathTex(r"\pi \approx 3{,}14", color=HIGHLIGHT, font_size=48).next_to(mark, DOWN, buff=0.5)
        self.play(Create(mark), Write(pl))

        res = VGroup(MathTex(r"\frac{C}{d} = \pi", font_size=TITLE_SIZE),
                     MathTex(r"C = \pi d = 2\pi r", font_size=TITLE_SIZE - 8, color=PRIMARY)).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        res.move_to(RIGHT * 4.6 + UP * 1.8)
        self.play(Write(res[0]))
        self.play(Write(res[1]))
        self.wait(2)
