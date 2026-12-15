from manim import *

from shared.style import *

STEPS = [
    (1, 0, -2, "y = x^2 - 2"),
    (2, 0, -2, "y = 2x^2 - 2"),
    (0.5, 0, -2, r"y = \tfrac{1}{2}x^2 - 2"),
    (-1, 0, 2, "y = -x^2 + 2"),
    (-1, 2, 2, "y = -x^2 + 2x + 2"),
]


def visible_range(f, lo=-4, hi=4, ymax=4.2):
    xs = np.linspace(lo, hi, 801)
    ok = [x for x in xs if abs(f(x)) <= ymax]
    return [min(ok), max(ok)]


class ParabolaMoves(Scene):
    """y = ax² + bx + c: a opens and flips the parabola, c lifts it, b moves the vertex sideways."""

    def construct(self):
        axes = Axes(x_range=[-4, 4, 1], y_range=[-4, 4, 1], x_length=7, y_length=7, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.6)
        self.play(Create(axes))
        a, b, c = ValueTracker(1), ValueTracker(0), ValueTracker(-2)
        f = lambda x: a.get_value() * x**2 + b.get_value() * x + c.get_value()
        curve = always_redraw(lambda: axes.plot(f, x_range=visible_range(f), color=PRIMARY, stroke_width=5))
        vx = lambda: -b.get_value() / (2 * a.get_value())
        vertex = always_redraw(lambda: Dot(axes.c2p(vx(), f(vx())), radius=0.12, color=ACCENT))
        axis = always_redraw(lambda: DashedLine(axes.c2p(vx(), -4), axes.c2p(vx(), 4), color=ACCENT, stroke_opacity=0.6))
        self.play(Create(curve), FadeIn(vertex), Create(axis))

        def formula(tex):
            return MathTex(tex, font_size=TITLE_SIZE - 6, color=TEXT_COLOR).to_corner(UR, buff=0.7)

        lbl = formula(STEPS[0][3])
        self.play(Write(lbl))
        notes = VGroup(
            MathTex("a > 0", r"\;\cup", color=SECONDARY, font_size=44),
            MathTex("a < 0", r"\;\cap", color=HIGHLIGHT, font_size=44),
            MathTex(r"x_0 = -\frac{b}{2a}", color=ACCENT, font_size=44),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).next_to(lbl, DOWN, buff=0.9).align_to(lbl, LEFT)
        self.play(FadeIn(notes[0]))
        for i, (av, bv, cv, tex) in enumerate(STEPS[1:], start=1):
            new = formula(tex)
            self.play(a.animate.set_value(av), b.animate.set_value(bv), c.animate.set_value(cv),
                      FadeOut(lbl, shift=UP * 0.2), FadeIn(new, shift=UP * 0.2), run_time=1.6)
            lbl = new
            if i == 3:
                self.play(FadeIn(notes[1]))
            if i == 4:
                self.play(FadeIn(notes[2]))
            self.wait(0.5)
        self.wait(1.5)
