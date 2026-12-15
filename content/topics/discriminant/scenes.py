from manim import *

from shared.style import *

CASES = [(-3, "16", r"D > 0", SECONDARY), (1, "0", r"D = 0", ACCENT), (3, "-8", r"D < 0", HIGHLIGHT)]


class ThreeCases(Scene):
    """y = x² − 2x + c for three values of c: two roots, one root, no roots, decided by D = b² − 4ac."""

    def construct(self):
        axes = Axes(x_range=[-3, 5, 1], y_range=[-4, 6, 1], x_length=7, y_length=7, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.6)
        self.play(Create(axes))
        c = ValueTracker(-3)
        f = lambda x: x**2 - 2 * x + c.get_value()

        def rng():
            xs = np.linspace(-3, 5, 801)
            ok = [x for x in xs if -4 <= f(x) <= 6]
            return [min(ok), max(ok)]

        curve = always_redraw(lambda: axes.plot(f, x_range=rng(), color=PRIMARY, stroke_width=5))
        self.play(Create(curve))
        gen = MathTex(r"D = b^2 - 4ac", font_size=TITLE_SIZE - 6, color=TEXT_COLOR).next_to(axes, RIGHT, buff=0.6).to_edge(UP, buff=0.7)
        self.play(Write(gen))

        shown = VGroup()
        for i, (cv, dval, tex, color) in enumerate(CASES):
            if i:
                self.play(c.animate.set_value(cv), FadeOut(shown), run_time=1.5)
            eq = MathTex(rf"x^2 - 2x {'+' if cv > 0 else '-'} {abs(cv)}", font_size=44, color=TEXT_COLOR)
            d = MathTex(rf"D = 4 - 4 \cdot {cv if cv > 0 else f'({cv})'} = {dval}", font_size=40, color=color)
            verdict = MathTex(tex, color=color, font_size=TITLE_SIZE)
            disc = (4 - 4 * cv)
            roots = [] if disc < 0 else sorted({(2 - np.sqrt(disc)) / 2, (2 + np.sqrt(disc)) / 2})
            dots = VGroup(*[Dot(axes.c2p(r, 0), radius=0.13, color=color) for r in roots])
            count = MathTex(str(len(roots)), color=color, font_size=TITLE_SIZE)
            group = VGroup(eq, d, VGroup(verdict, MathTex(r"\Rightarrow", font_size=48), count).arrange(RIGHT, buff=0.3))
            group.arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(gen, DOWN, buff=0.8).align_to(gen, LEFT)
            self.play(FadeIn(group[0]), Write(group[1]))
            self.play(Write(group[2]), *([LaggedStart(*[GrowFromCenter(dt) for dt in dots], lag_ratio=0.3)] if len(dots) else []))
            shown = VGroup(group, dots)
            self.wait(1.2)

        formula = MathTex(r"x = \frac{-b \pm \sqrt{D}}{2a}", font_size=TITLE_SIZE, color=PRIMARY)
        formula.next_to(gen, DOWN, buff=0.8).align_to(gen, LEFT)
        self.play(FadeOut(shown), c.animate.set_value(-3), run_time=1.2)
        self.play(Write(formula))
        self.wait(2)
