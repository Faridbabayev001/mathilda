from manim import *

from shared.style import *


class CountTheDoublings(Scene):
    """log₂ 8 = 3: three doublings from 1 reach 8. Then y = log₂ x is the mirror of y = 2ˣ."""

    def construct(self):
        # Count the doublings: 1 → 2 → 4 → 8
        sizes = [1, 2, 4, 8]
        u = 0.32
        boxes = VGroup()
        for s in sizes:
            g = VGroup(*[Square(u, stroke_width=1.5, color=BG_COLOR, fill_color=PRIMARY, fill_opacity=0.9) for _ in range(s)])
            g.arrange_in_grid(rows=1 if s < 8 else 2, buff=0)
            boxes.add(g)
        boxes.arrange(RIGHT, buff=1.1).shift(UP * 1.6)
        self.play(FadeIn(boxes[0]))
        arrows = VGroup()
        for i in range(3):
            a = Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.15, color=ACCENT, stroke_width=4)
            t = MathTex(r"\times 2", color=ACCENT, font_size=32).next_to(a, UP, buff=0.05)
            n = MathTex(str(i + 1), color=ACCENT, font_size=40).next_to(a, DOWN, buff=0.15)
            self.play(GrowArrow(a), FadeIn(t), TransformFromCopy(boxes[i], boxes[i + 1]), FadeIn(n), run_time=0.8)
            arrows.add(VGroup(a, t, n))
        nums = VGroup(*[MathTex(str(s), font_size=40).next_to(b, UP, buff=0.2) for s, b in zip(sizes, boxes)])
        self.play(FadeIn(nums))
        eqs = VGroup(MathTex("2^3 = 8", font_size=TITLE_SIZE), MathTex(r"\Leftrightarrow", font_size=TITLE_SIZE),
                     MathTex(r"\log_2 8 = 3", color=ACCENT, font_size=TITLE_SIZE)).arrange(RIGHT, buff=0.5).shift(DOWN * 1.2)
        self.play(Write(eqs))
        self.wait(1.2)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # Mirror of the exponential
        axes = Axes(x_range=[-2, 5, 1], y_range=[-2, 5, 1], x_length=6.8, y_length=6.8, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.7)
        diag = DashedLine(axes.c2p(-2, -2), axes.c2p(5, 5), color=MUTED)
        self.play(Create(axes), Create(diag))
        e = axes.plot(lambda x: 2**x, x_range=[-2, np.log2(5)], color=PRIMARY, stroke_width=5)
        l = axes.plot(lambda x: np.log2(x), x_range=[0.25, 5], color=ACCENT, stroke_width=5)
        et = MathTex("y = 2^x", color=PRIMARY, font_size=48).next_to(axes, RIGHT, buff=0.6).to_edge(UP, buff=0.9)
        lt = MathTex(r"y = \log_2 x", color=ACCENT, font_size=48).next_to(et, DOWN, buff=0.4).align_to(et, LEFT)
        self.play(Create(e), Write(et))
        m = e.copy()
        self.play(m.animate.apply_matrix([[0, 1], [1, 0]], about_point=axes.c2p(0, 0)).set_color(ACCENT), run_time=2)
        self.remove(m)
        self.add(l)
        self.play(Write(lt))
        pts = VGroup(Dot(axes.c2p(2, 4), color=PRIMARY), Dot(axes.c2p(4, 2), color=ACCENT))
        pl = VGroup(MathTex("(2;\\,4)", color=PRIMARY, font_size=34).next_to(pts[0], LEFT, buff=0.12),
                    MathTex("(4;\\,2)", color=ACCENT, font_size=34).next_to(pts[1], DOWN, buff=0.15))
        self.play(FadeIn(pts), FadeIn(pl))
        self.wait(2)
