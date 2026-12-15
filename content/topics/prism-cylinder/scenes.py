from manim import *

from shared.style import *


class CylinderNet(Scene):
    """A cylinder's side unrolls into a rectangle 2πr × h; two discs close the net. Volume: base × height."""

    def construct(self):
        r, h = 1.0, 2.6
        C = LEFT * 4.4 + DOWN * 0.2
        ry = 0.3  # ellipse squash
        top = Ellipse(width=2 * r, height=2 * ry, color=PRIMARY, stroke_width=5, fill_color=PRIMARY, fill_opacity=0.5).move_to(C + UP * h / 2)
        bottom = Ellipse(width=2 * r, height=2 * ry, color=PRIMARY, stroke_width=5).move_to(C + DOWN * h / 2)
        sides = VGroup(Line(C + LEFT * r + UP * h / 2, C + LEFT * r + DOWN * h / 2, color=PRIMARY, stroke_width=5),
                       Line(C + RIGHT * r + UP * h / 2, C + RIGHT * r + DOWN * h / 2, color=PRIMARY, stroke_width=5))
        body = Rectangle(width=2 * r, height=h, stroke_width=0, fill_color=SECONDARY, fill_opacity=0.35).move_to(C)
        cyl = VGroup(body, sides, bottom, top)
        self.play(FadeIn(cyl))
        rl = MathTex("r", font_size=40, color=ACCENT).next_to(top, UP, buff=0.05)
        hl = MathTex("h", font_size=40, color=ACCENT).next_to(sides[1], RIGHT, buff=0.1)
        self.play(FadeIn(rl), FadeIn(hl))

        # Unroll the side into a rectangle of width 2πr
        W = TAU * r * 0.75
        rect = Rectangle(width=W, height=h, color=SECONDARY, stroke_width=5, fill_color=SECONDARY, fill_opacity=0.5)
        rect.move_to(RIGHT * 0.3 + DOWN * 0.2)
        self.play(TransformFromCopy(VGroup(body, sides), rect), run_time=2)
        d1 = Circle(radius=r * 0.75, color=PRIMARY, stroke_width=5, fill_color=PRIMARY, fill_opacity=0.5).next_to(rect, UP, buff=0)
        d2 = d1.copy().next_to(rect, DOWN, buff=0)
        self.play(TransformFromCopy(top, d1), TransformFromCopy(bottom, d2), run_time=1.3)
        bw = Brace(rect, DOWN, buff=d2.height + 0.1, color=TEXT_COLOR)
        lw = MathTex(r"2\pi r", font_size=40).next_to(bw, DOWN, buff=0.1)
        lh2 = MathTex("h", font_size=40, color=ACCENT).next_to(rect, RIGHT, buff=0.15)
        self.play(GrowFromCenter(bw), Write(lw), FadeIn(lh2))

        res = VGroup(MathTex(r"2\pi r \cdot h + 2\pi r^2", font_size=40, color=SECONDARY),
                     MathTex(r"V = \pi r^2 \cdot h", font_size=48, color=PRIMARY)).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        res.move_to(RIGHT * 5.0 + UP * 0.6).to_edge(RIGHT, buff=0.5)
        self.play(Write(res[0]))
        self.play(Write(res[1]))
        self.wait(2)
