from manim import *

from shared.style import *

f = lambda x: -x ** 2 + 4 * x   # upper
g = lambda x: x                  # lower


class VerticalStrips(Scene):
    """Vertical strips of height f(x) − g(x) fill the region between the parabola and the line; the area is 4,5."""

    def construct(self):
        axes = Axes(x_range=[-0.5, 4.3, 1], y_range=[-0.5, 4.5, 1], x_length=7.2, y_length=6.4, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 26}).to_edge(LEFT, buff=0.6)
        gf = axes.plot(f, x_range=[-0.2, 4.1], color=PRIMARY, stroke_width=5)
        gg = axes.plot(g, x_range=[-0.4, 4.2], color=SECONDARY, stroke_width=5)
        lf = MathTex(r"f(x) = 4x - x^2", color=PRIMARY, font_size=36)
        lg = MathTex(r"g(x) = x", color=SECONDARY, font_size=36)
        VGroup(lf, lg).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.9 + UP * 2.8)
        self.play(Create(axes))
        self.play(Create(gf), Create(gg), Write(lf), Write(lg))
        pts = VGroup(Dot(axes.c2p(0, 0), color=ACCENT), Dot(axes.c2p(3, 3), color=ACCENT))
        self.play(FadeIn(pts))

        x = ValueTracker(0.15)
        DX = 0.2

        def strip():
            x0 = x.get_value()
            return VGroup(Polygon(axes.c2p(x0, g(x0)), axes.c2p(x0 + DX, g(x0)), axes.c2p(x0 + DX, f(x0)), axes.c2p(x0, f(x0)),
                                  stroke_color=TEXT_COLOR, stroke_width=2, fill_color=ACCENT, fill_opacity=0.9),
                          Brace(Line(axes.c2p(x0 + DX, g(x0)), axes.c2p(x0 + DX, f(x0))), RIGHT, buff=0.05, color=ACCENT))

        st = always_redraw(strip)
        hl = MathTex(r"f(x) - g(x)", color=ACCENT, font_size=34).move_to(RIGHT * 3.9 + UP * 1.4)
        self.play(FadeIn(st), Write(hl))
        self.play(x.animate.set_value(2.6), run_time=3, rate_func=smooth)
        self.play(FadeOut(st))

        strips = VGroup(*[Polygon(axes.c2p(t, g(t)), axes.c2p(t + 0.1, g(t)), axes.c2p(t + 0.1, f(t)), axes.c2p(t, f(t)),
                                  stroke_width=0, fill_color=ACCENT, fill_opacity=0.75) for t in np.arange(0, 3, 0.1)])
        self.play(LaggedStart(*[FadeIn(s) for s in strips], lag_ratio=0.08), run_time=2.5)
        region = axes.get_area(gf, x_range=[0, 3], bounded_graph=gg, color=ACCENT, opacity=0.75)
        self.play(FadeIn(region), FadeOut(strips))

        eqs = VGroup(MathTex(r"S = \int_0^3 \big(f(x) - g(x)\big)\,dx", font_size=BODY_SIZE),
                     MathTex(r"= \int_0^3 (3x - x^2)\,dx", font_size=BODY_SIZE),
                     MathTex(r"= \tfrac{27}{2} - 9 = 4{,}5", color=ACCENT, font_size=BODY_SIZE + 4))
        eqs.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.9 + DOWN * 1.2)
        for e in eqs:
            self.play(Write(e), run_time=0.9)
        self.wait(2)
