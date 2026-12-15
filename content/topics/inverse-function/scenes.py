from manim import *

from shared.style import *


class MirrorInDiagonal(Scene):
    """y = 2x + 1 and its inverse y = (x − 1)/2 are mirror images across y = x; (1; 3) swaps to (3; 1)."""

    def construct(self):
        axes = Axes(x_range=[-3, 5, 1], y_range=[-3, 5, 1], x_length=7, y_length=7, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.6)
        self.play(Create(axes))
        diag = DashedLine(axes.c2p(-3, -3), axes.c2p(5, 5), color=MUTED)
        dl = MathTex("y = x", color=MUTED, font_size=36).next_to(axes.c2p(4.2, 4.2), DR, buff=0.1)
        self.play(Create(diag), FadeIn(dl))

        f = axes.plot(lambda x: 2 * x + 1, x_range=[-2, 2], color=PRIMARY, stroke_width=5)
        ft = MathTex("f(x) = 2x + 1", color=PRIMARY, font_size=48).next_to(axes, RIGHT, buff=0.6).to_edge(UP, buff=0.8)
        self.play(Create(f), Write(ft))

        p = Dot(axes.c2p(1, 3), radius=0.12, color=PRIMARY)
        pl = MathTex("(1;\\,3)", color=PRIMARY, font_size=36).next_to(p, RIGHT, buff=0.15)
        self.play(GrowFromCenter(p), Write(pl))

        g = axes.plot(lambda x: (x - 1) / 2, x_range=[-3, 5], color=SECONDARY, stroke_width=5)
        mirror = f.copy()
        self.play(mirror.animate.apply_matrix([[0, 1], [1, 0]], about_point=axes.c2p(0, 0)).set_color(SECONDARY),
                  run_time=2)
        self.remove(mirror)
        self.add(g)
        q = Dot(axes.c2p(3, 1), radius=0.12, color=SECONDARY)
        ql = MathTex("(3;\\,1)", color=SECONDARY, font_size=36).next_to(q, DOWN, buff=0.15)
        link = DashedLine(p.get_center(), q.get_center(), color=ACCENT)
        self.play(Create(link), TransformFromCopy(p, q), TransformFromCopy(pl, ql))
        gt = MathTex(r"f^{-1}(x) = \frac{x - 1}{2}", color=SECONDARY, font_size=48).next_to(ft, DOWN, buff=0.6).align_to(ft, LEFT)
        self.play(Write(gt))
        swap = MathTex(r"(a;\,b) \;\leftrightarrow\; (b;\,a)", color=ACCENT, font_size=44).next_to(gt, DOWN, buff=0.8).align_to(ft, LEFT)
        self.play(FadeIn(swap))
        self.wait(2)
