from manim import *

from shared.style import *

FAMILY = [(1, PRIMARY), (2, SECONDARY), (3, ACCENT), (4, HIGHLIGHT)]


class PowerFamily(Scene):
    """y = xⁿ for n = 1..4: even powers are symmetric, odd ones pass through the origin with a twist;
    all meet at (1; 1) and, near 0, higher powers hug the axis."""

    def construct(self):
        axes = Axes(x_range=[-2, 2, 1], y_range=[-2, 2, 1], x_length=7, y_length=7, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.6)
        self.play(Create(axes))
        legend = VGroup()
        curves = VGroup()
        for n, color in FAMILY:
            lim = 2 ** (1 / n)
            c = axes.plot(lambda x, n=n: x**n, x_range=[-lim, lim], color=color, stroke_width=5)
            t = MathTex(rf"y = x^{n}" if n > 1 else "y = x", color=color, font_size=48)
            if legend:
                t.next_to(legend[-1], DOWN, buff=0.35, aligned_edge=LEFT)
            else:
                t.next_to(axes, RIGHT, buff=0.7).to_edge(UP, buff=0.8)
            self.play(Create(c), Write(t), run_time=1.1)
            curves.add(c)
            legend.add(t)
        self.wait(0.5)

        meet = VGroup(Dot(axes.c2p(1, 1), radius=0.12, color=TEXT_COLOR), Dot(axes.c2p(0, 0), radius=0.12, color=TEXT_COLOR))
        ml = MathTex("(1;\\,1)", font_size=36).next_to(meet[0], RIGHT, buff=0.15)
        self.play(GrowFromCenter(meet[0]), GrowFromCenter(meet[1]), Write(ml))
        self.wait(0.8)

        # Even vs odd
        even = VGroup(curves[1], curves[3])
        odd = VGroup(curves[0], curves[2])
        self.play(odd.animate.set_stroke(opacity=0.15), legend[0].animate.set_opacity(0.3), legend[2].animate.set_opacity(0.3))
        ev = MathTex(r"(-x)^{2k} = x^{2k}", font_size=40, color=TEXT_COLOR).next_to(legend, DOWN, buff=0.7).align_to(legend, LEFT)
        self.play(Write(ev))
        self.wait(1)
        self.play(odd.animate.set_stroke(opacity=1), even.animate.set_stroke(opacity=0.15),
                  legend[0].animate.set_opacity(1), legend[2].animate.set_opacity(1),
                  legend[1].animate.set_opacity(0.3), legend[3].animate.set_opacity(0.3), FadeOut(ev))
        od = MathTex(r"(-x)^{2k+1} = -x^{2k+1}", font_size=40, color=TEXT_COLOR).move_to(ev, aligned_edge=LEFT)
        self.play(Write(od))
        self.wait(1)
        self.play(even.animate.set_stroke(opacity=1), legend.animate.set_opacity(1), FadeOut(od))
        self.wait(1.5)
