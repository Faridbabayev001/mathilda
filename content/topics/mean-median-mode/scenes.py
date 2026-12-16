from manim import *

from shared.style import *

DATA = [1, 3, 3, 3, 5, 6, 7, 12]   # mean 5, median 4, mode 3
MEAN = sum(DATA) / len(DATA)


class BalancePoint(Scene):
    """The data as weights on a beam: the beam balances exactly at the mean; the median splits the dots in half."""

    def construct(self):
        line = NumberLine(x_range=[0, 13, 1], length=12, include_numbers=True, font_size=28, color=MUTED).shift(DOWN * 1.2)
        self.play(Create(line))

        dots = VGroup()
        counts = {}
        for v in DATA:
            h = counts.get(v, 0)
            counts[v] = h + 1
            dots.add(Dot(line.n2p(v) + UP * (0.3 + 0.4 * h), radius=0.16, color=PRIMARY))
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.5) for d in dots], lag_ratio=0.12), run_time=1.6)

        # A beam with a fulcrum: it tilts towards the heavier side until the fulcrum reaches the mean
        f = ValueTracker(2.0)
        world = VGroup(line, dots)
        base, step = line.n2p(0), line.n2p(1) - line.n2p(0)
        flat = lambda v: base + step * v  # positions on the level line, unaffected by the tilt

        def tilt():
            torque = sum(v - f.get_value() for v in DATA)
            return -np.clip(torque * 0.012, -0.22, 0.22)

        def fulcrum():
            p = flat(f.get_value())
            return Triangle(color=ACCENT, fill_color=ACCENT, fill_opacity=1).scale(0.28).move_to(p + DOWN * 0.55)

        piv = always_redraw(fulcrum)
        self.play(FadeIn(piv))
        self.add(world)  # the group must be in the scene for its updater to run
        world.save_state()
        world.add_updater(lambda m: m.restore().rotate(tilt(), about_point=flat(f.get_value()) + DOWN * 0.3))
        self.play(f.animate.set_value(MEAN), run_time=4, rate_func=smooth)
        world.clear_updaters()
        world.restore()

        mean_lab = MathTex(r"\bar x = \frac{1+3+3+3+5+6+7+12}{8} = 5", color=ACCENT, font_size=40).to_edge(UP, buff=0.5)
        self.play(Write(mean_lab))
        self.wait(0.5)

        # Median: four dots on each side
        med = DashedLine(line.n2p(4) + DOWN * 0.3, line.n2p(4) + UP * 2.0, color=SECONDARY, stroke_width=4)
        med_lab = MathTex(r"\mathrm{Me} = \frac{3+5}{2} = 4", color=SECONDARY, font_size=38).next_to(mean_lab, DOWN, buff=0.35)
        self.play(Create(med), Write(med_lab))
        self.play(*[Indicate(d, color=SECONDARY) for d in dots[:4]])
        self.play(*[Indicate(d, color=SECONDARY) for d in dots[4:]])

        # Mode: the tallest stack
        box = SurroundingRectangle(VGroup(dots[1], dots[2], dots[3]), color=HIGHLIGHT, buff=0.12)
        mode_lab = MathTex(r"\mathrm{Mo} = 3", color=HIGHLIGHT, font_size=38).next_to(med_lab, DOWN, buff=0.3)
        self.play(Create(box), Write(mode_lab))
        self.wait(2)
