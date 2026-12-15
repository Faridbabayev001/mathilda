from manim import *

from shared.style import *

POLYS = [
    (lambda x: 0.6 * x + 0.5, "ax + b", 1, PRIMARY),
    (lambda x: 0.3 * x**2 - 1.8, "ax^2 + bx + c", 2, SECONDARY),
    (lambda x: 0.1 * (x + 2.8) * x * (x - 2.8), r"ax^3 + \dots", 3, ACCENT),
    (lambda x: 0.045 * (x + 3.2) * (x + 1.2) * (x - 1.2) * (x - 3.2) - 0.4, r"ax^4 + \dots", 4, HIGHLIGHT),
]


class TurnsWithDegree(Scene):
    """Degree 1, 2, 3, 4: the graph gains a turn with each degree."""

    def construct(self):
        axes = Axes(x_range=[-4, 4, 1], y_range=[-3, 3, 1], x_length=8, y_length=6, tips=False,
                    axis_config={"color": MUTED}).to_edge(LEFT, buff=0.5)
        self.play(Create(axes))

        graph = label = deg = None
        for f, tex, n, color in POLYS:
            g = axes.plot(f, x_range=[-3.9, 3.9], color=color, stroke_width=5)
            lbl = MathTex("y", "=", tex, font_size=BODY_SIZE + 4).to_corner(UR, buff=0.7)
            lbl[2].set_color(color)
            d = MathTex(rf"n = {n}", color=color, font_size=TITLE_SIZE).next_to(lbl, DOWN, buff=0.8).align_to(lbl, LEFT)
            if graph is None:
                self.play(Create(g), Write(lbl), Write(d))
            else:
                self.play(Transform(graph, g), Transform(label, lbl), Transform(deg, d), run_time=1.5)
                g = graph
            graph, label, deg = (graph or g), (label or lbl), (deg or d)

            # Mark where it crosses the x-axis
            xs = np.linspace(-3.9, 3.9, 4000)
            ys = f(xs)
            roots = [xs[i] for i in range(len(xs) - 1) if ys[i] == 0 or ys[i] * ys[i + 1] < 0]
            dots = VGroup(*[Dot(axes.c2p(r, 0), radius=0.09, color=TEXT_COLOR) for r in roots])
            self.play(LaggedStart(*[GrowFromCenter(dt) for dt in dots], lag_ratio=0.2), run_time=0.6)
            self.wait(0.6)
            self.play(FadeOut(dots), run_time=0.3)
        self.wait(1.5)
