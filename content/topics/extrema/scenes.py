from manim import *

from shared.style import *

f = lambda x: (x ** 3 - 3 * x) / 2
df = lambda x: (3 * x ** 2 - 3) / 2


class SignOfDerivative(Scene):
    """Where f′ > 0 the graph goes up, where f′ < 0 it goes down; f′ = 0 at the top and the bottom."""

    def construct(self):
        top = Axes(x_range=[-2.3, 2.3, 1], y_range=[-1.8, 1.8, 1], x_length=9, y_length=3.3, tips=False,
                   axis_config={"color": MUTED}).to_edge(UP, buff=0.35)
        bot = Axes(x_range=[-2.3, 2.3, 1], y_range=[-2, 4.2, 2], x_length=9, y_length=3.0, tips=False,
                   axis_config={"color": MUTED}).to_edge(DOWN, buff=0.35)
        VGroup(top, bot).shift(LEFT * 1.4)
        lab_f = MathTex(r"f(x)", color=TEXT_COLOR, font_size=38).next_to(top, RIGHT, buff=0.3)
        lab_d = MathTex(r"f'(x)", color=TEXT_COLOR, font_size=38).next_to(bot, RIGHT, buff=0.3)
        self.play(Create(top), Create(bot), Write(lab_f), Write(lab_d))

        # Graph of f, coloured by the sign of f′
        pieces = VGroup(top.plot(f, x_range=[-2.2, -1], color=SECONDARY, stroke_width=6),
                        top.plot(f, x_range=[-1, 1], color=HIGHLIGHT, stroke_width=6),
                        top.plot(f, x_range=[1, 2.2], color=SECONDARY, stroke_width=6))
        dpieces = VGroup(bot.plot(df, x_range=[-2.2, -1], color=SECONDARY, stroke_width=5),
                         bot.plot(df, x_range=[-1, 1], color=HIGHLIGHT, stroke_width=5),
                         bot.plot(df, x_range=[1, 2.2], color=SECONDARY, stroke_width=5))
        x = ValueTracker(-2.2)

        def tangent():
            x0 = x.get_value()
            k = df(x0)
            c = SECONDARY if k > 0.02 else HIGHLIGHT if k < -0.02 else ACCENT
            return VGroup(Line(top.c2p(x0 - 0.45, f(x0) - 0.45 * k), top.c2p(x0 + 0.45, f(x0) + 0.45 * k), color=ACCENT, stroke_width=4),
                          Dot(top.c2p(x0, f(x0)), color=c, radius=0.09),
                          DashedLine(top.c2p(x0, f(x0)), bot.c2p(x0, df(x0)), color=MUTED, stroke_width=1.5),
                          Dot(bot.c2p(x0, df(x0)), color=c, radius=0.09))

        tan = always_redraw(tangent)
        self.add(tan)
        for i, (a, b) in enumerate(((-2.2, -1), (-1, 1), (1, 2.2))):
            self.play(Create(pieces[i]), Create(dpieces[i]), x.animate.set_value(b), run_time=2, rate_func=linear)
            if i < 2:
                self.wait(0.4)
        self.play(FadeOut(tan))

        sign_area = VGroup(
            Polygon(bot.c2p(-2.2, 0), *[bot.c2p(t, df(t)) for t in np.linspace(-2.2, -1, 20)], stroke_width=0,
                    fill_color=SECONDARY, fill_opacity=0.3),
            Polygon(*[bot.c2p(t, df(t)) for t in np.linspace(-1, 1, 30)], stroke_width=0, fill_color=HIGHLIGHT, fill_opacity=0.3),
            Polygon(bot.c2p(2.2, 0), *[bot.c2p(t, df(t)) for t in np.linspace(1, 2.2, 20)][::-1], stroke_width=0,
                    fill_color=SECONDARY, fill_opacity=0.3))
        signs = VGroup(MathTex("+", color=SECONDARY, font_size=48).move_to(bot.c2p(-1.75, 1.0)),
                       MathTex("-", color=HIGHLIGHT, font_size=48).move_to(bot.c2p(0, -0.7)),
                       MathTex("+", color=SECONDARY, font_size=48).move_to(bot.c2p(1.75, 1.0)))
        self.play(FadeIn(sign_area), FadeIn(signs))

        mx = VGroup(Dot(top.c2p(-1, f(-1)), color=ACCENT, radius=0.12), Dot(top.c2p(1, f(1)), color=ACCENT, radius=0.12))
        tops = VGroup(Line(top.c2p(-1.45, 1), top.c2p(-0.55, 1), color=ACCENT, stroke_width=4),
                      Line(top.c2p(0.55, -1), top.c2p(1.45, -1), color=ACCENT, stroke_width=4))
        zeros = VGroup(Dot(bot.c2p(-1, 0), color=ACCENT, radius=0.1), Dot(bot.c2p(1, 0), color=ACCENT, radius=0.1))
        lab = MathTex(r"f'(x) = 0", color=ACCENT, font_size=40).to_edge(RIGHT, buff=0.3).shift(UP * 0.1)
        self.play(FadeIn(mx), Create(tops), FadeIn(zeros), Write(lab))
        self.wait(2)
