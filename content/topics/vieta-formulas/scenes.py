from manim import *

from shared.style import *


class RootsSumProduct(Scene):
    """Roots x₁, x₂ slide along the axis; the parabola (x − x₁)(x − x₂) and the sum and product follow them."""

    def construct(self):
        axes = Axes(x_range=[-4, 5, 1], y_range=[-5, 5, 1], x_length=7, y_length=7, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.6)
        self.play(Create(axes))
        r1, r2 = ValueTracker(1), ValueTracker(3)
        f = lambda x: (x - r1.get_value()) * (x - r2.get_value())

        def rng():
            xs = np.linspace(-4, 5, 901)
            ok = [x for x in xs if -5 <= f(x) <= 5]
            return [min(ok), max(ok)]

        curve = always_redraw(lambda: axes.plot(f, x_range=rng(), color=PRIMARY, stroke_width=5))
        d1 = always_redraw(lambda: Dot(axes.c2p(r1.get_value(), 0), radius=0.13, color=SECONDARY))
        d2 = always_redraw(lambda: Dot(axes.c2p(r2.get_value(), 0), radius=0.13, color=HIGHLIGHT))
        self.play(Create(curve), GrowFromCenter(d1), GrowFromCenter(d2))

        eq = MathTex("x^2", "-", "p", "x", "+", "q", "=", "0", font_size=TITLE_SIZE - 6).next_to(axes, RIGHT, buff=0.7).to_edge(UP, buff=0.7)
        eq[2].set_color(ACCENT)
        eq[5].set_color(ACCENT)
        self.play(Write(eq))

        def fmt(v):
            v = round(v, 1)
            s = f"{v:g}".replace(".", "{,}")
            return s

        def readout():
            a, b = r1.get_value(), r2.get_value()
            g = VGroup(
                MathTex(rf"x_1 = {fmt(a)}", color=SECONDARY, font_size=44),
                MathTex(rf"x_2 = {fmt(b)}", color=HIGHLIGHT, font_size=44),
                MathTex(rf"x_1 + x_2 = {fmt(a + b)}", color=ACCENT, font_size=44),
                MathTex(rf"x_1 \cdot x_2 = {fmt(a * b)}", color=ACCENT, font_size=44),
            ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
            return g.next_to(eq, DOWN, buff=0.8).align_to(eq, LEFT)

        nums = always_redraw(readout)
        self.play(FadeIn(nums))
        self.wait(0.6)
        for a, b in ((-1, 3), (-2, 2), (0.5, 4), (1, 3)):
            self.play(r1.animate.set_value(a), r2.animate.set_value(b), run_time=2)
            self.wait(0.5)

        rule = VGroup(MathTex(r"p = x_1 + x_2", color=ACCENT, font_size=48),
                      MathTex(r"q = x_1 \cdot x_2", color=ACCENT, font_size=48)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        rule.move_to(nums, aligned_edge=UL)
        nums.clear_updaters()
        self.play(FadeOut(nums[:2]), ReplacementTransform(nums[2:], rule))
        self.wait(2)
