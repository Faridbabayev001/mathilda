from manim import *

from shared.style import *


class ScaleFromPoint(Scene):
    """A triangle is scaled from a point by k = 2: every side doubles, every angle stays."""

    def construct(self):
        O = np.array([-6.2, -2.6, 0])
        A, B, C = np.array([-5.0, -2.0, 0]), np.array([-3.2, -2.0, 0]), np.array([-4.4, -0.6, 0])
        small = Polygon(A, B, C, color=PRIMARY, fill_opacity=0.4, stroke_width=5)
        o = Dot(O, color=TEXT_COLOR)
        ol = MathTex("O", font_size=36).next_to(o, DL, buff=0.1)
        self.play(FadeIn(o), Write(ol), Create(small))
        k = ValueTracker(1)
        rays = VGroup(*[DashedLine(O, O + 2.15 * (P - O), color=MUTED, stroke_width=3) for P in (A, B, C)])
        self.play(Create(rays))
        big = always_redraw(lambda: Polygon(*[O + k.get_value() * (P - O) for P in (A, B, C)],
                                            color=SECONDARY, fill_opacity=0.25, stroke_width=5))
        self.add(big)
        self.play(k.animate.set_value(2), run_time=2.2)
        big.clear_updaters()

        # Angles match
        def ang_sector(P, Q, R, color, scale):
            a1 = np.arctan2(*(Q - P)[1::-1]); a2 = np.arctan2(*(R - P)[1::-1])
            start, sweep = a1, (a2 - a1) % TAU
            if sweep > PI:
                start, sweep = a2, TAU - sweep
            return Sector(radius=0.35 * scale, start_angle=start, angle=sweep, arc_center=P, color=color, fill_opacity=0.9, stroke_width=0)

        bigpts = [O + 2 * (P - O) for P in (A, B, C)]
        s1 = VGroup(ang_sector(A, B, C, ACCENT, 1), ang_sector(B, C, A, HIGHLIGHT, 1))
        s2 = VGroup(ang_sector(bigpts[0], bigpts[1], bigpts[2], ACCENT, 1.6), ang_sector(bigpts[1], bigpts[2], bigpts[0], HIGHLIGHT, 1.6))
        self.play(FadeIn(s1), FadeIn(s2))

        res = VGroup(
            MathTex(r"\frac{A'B'}{AB} = \frac{B'C'}{BC} = \frac{A'C'}{AC} = k", font_size=44),
            MathTex(r"k = 2", font_size=48, color=SECONDARY),
            MathTex(r"S' = k^2 S = 4S", font_size=48, color=ACCENT),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 3.4 + UP * 1.2)
        self.play(LaggedStart(*[Write(r) for r in res], lag_ratio=0.6), run_time=3)
        self.wait(2)
