from manim import *

from shared.style import *

f = lambda x: 0.5 + 0.4 * x + 0.5 * np.sin(1.6 * x)
A0 = 0.0


def area(x: float) -> float:
    """A(x) = ∫₀ˣ f(t) dt, in closed form."""
    return 0.5 * x + 0.2 * x ** 2 + 0.5 / 1.6 * (1 - np.cos(1.6 * x))


class AreaGrowsWithHeight(Scene):
    """The area A(x) under f grows; a step dx adds a thin strip of height f(x), so A′(x) = f(x)."""

    def construct(self):
        top = Axes(x_range=[0, 4.2, 1], y_range=[0, 2.6, 1], x_length=7.4, y_length=3.2, tips=False,
                   axis_config={"color": MUTED}).to_corner(UL, buff=0.4)
        bot = Axes(x_range=[0, 4.2, 1], y_range=[0, 5, 1], x_length=7.4, y_length=3.0, tips=False,
                   axis_config={"color": MUTED}).to_corner(DL, buff=0.4)
        graph = top.plot(f, x_range=[0, 4.1], color=PRIMARY, stroke_width=5)
        lab_f = MathTex("f(x)", color=PRIMARY, font_size=38).next_to(top.c2p(0, 2.6), RIGHT, buff=0.3)
        lab_a = MathTex("A(x)", color=SECONDARY, font_size=38).next_to(bot.c2p(0, 5), RIGHT, buff=0.3)
        self.play(Create(top), Create(bot), Create(graph), Write(lab_f), Write(lab_a))

        x = ValueTracker(0.01)
        DX = 0.25
        region = always_redraw(lambda: top.get_area(graph, x_range=[A0, x.get_value()], color=SECONDARY, opacity=0.55))
        acurve = always_redraw(lambda: bot.plot(area, x_range=[A0, x.get_value()], color=SECONDARY, stroke_width=5))
        adot = always_redraw(lambda: Dot(bot.c2p(x.get_value(), area(x.get_value())), color=SECONDARY, radius=0.09))
        link = always_redraw(lambda: DashedLine(top.c2p(x.get_value(), 0), bot.c2p(x.get_value(), area(x.get_value())),
                                                color=MUTED, stroke_width=1.5))
        self.add(region, acurve, adot, link)
        self.play(x.animate.set_value(2.0), run_time=3, rate_func=linear)

        # A thin strip: width dx, height f(x)
        x0 = 2.0
        strip = Polygon(top.c2p(x0, 0), top.c2p(x0 + DX, 0), top.c2p(x0 + DX, f(x0)), top.c2p(x0, f(x0)),
                        stroke_color=TEXT_COLOR, stroke_width=2, fill_color=ACCENT, fill_opacity=0.9)
        ldx = MathTex("dx", color=ACCENT, font_size=30).next_to(strip, DOWN, buff=0.1)
        lh = MathTex("f(x)", color=ACCENT, font_size=30).next_to(strip, RIGHT, buff=0.1)
        self.play(FadeIn(strip), FadeIn(ldx), FadeIn(lh))
        eqs = VGroup(MathTex(r"dA = f(x)\,dx", font_size=BODY_SIZE + 2),
                     MathTex(r"A'(x) = f(x)", color=ACCENT, font_size=BODY_SIZE + 2),
                     MathTex(r"\int_a^b f(x)\,dx = F(b) - F(a)", font_size=BODY_SIZE))
        eqs.arrange(DOWN, buff=0.5, aligned_edge=LEFT).to_edge(RIGHT, buff=0.35)
        eqs[2].shift(DOWN * 0.1)
        self.play(Write(eqs[0]))
        self.play(Write(eqs[1]))
        self.play(FadeOut(strip), FadeOut(ldx), FadeOut(lh))
        self.play(x.animate.set_value(4.0), run_time=2.5, rate_func=linear)
        self.play(Write(eqs[2]))
        self.wait(2)
