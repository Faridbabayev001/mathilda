from manim import *

from shared.style import *


class CutAndSlide(Scene):
    """Cut a right triangle off one end of a parallelogram and slide it to the other: a rectangle a × h."""

    def construct(self):
        a, h, sk = 4.4, 2.6, 1.4
        O = np.array([-5.4, -1.6, 0])
        P = [O, O + RIGHT * a, O + RIGHT * (a + sk) + UP * h, O + RIGHT * sk + UP * h]
        para = Polygon(*P, color=TEXT_COLOR, stroke_width=5, fill_color=PRIMARY, fill_opacity=0.6)
        self.play(Create(para), para.animate.set_fill(PRIMARY, 0.6))
        la = MathTex("a", font_size=44).next_to(Line(P[0], P[1]), DOWN, buff=0.15)
        hgt = DashedLine(P[3], O + RIGHT * sk, color=ACCENT, stroke_width=4)
        lh = MathTex("h", color=ACCENT, font_size=44).next_to(hgt, RIGHT, buff=0.1)
        ra = RightAngle(Line(O + RIGHT * sk, O + RIGHT * (sk + 1)), Line(O + RIGHT * sk, P[3]), length=0.25, color=ACCENT)
        self.play(FadeIn(la), Create(hgt), Write(lh), Create(ra))

        # Split into the triangle on the left and the rest
        left = Polygon(P[0], O + RIGHT * sk, P[3], color=TEXT_COLOR, stroke_width=4, fill_color=SECONDARY, fill_opacity=0.85)
        rest = Polygon(O + RIGHT * sk, P[1], P[2], P[3], color=TEXT_COLOR, stroke_width=4, fill_color=PRIMARY, fill_opacity=0.6)
        self.remove(para)
        self.add(rest, left, hgt, ra, lh)
        self.play(left.animate.shift(LEFT * 0.4), run_time=0.6)
        self.play(left.animate.shift(RIGHT * (a + 0.4)), run_time=1.6)
        rect_brace = Brace(VGroup(rest, left), DOWN, buff=0.15, color=TEXT_COLOR)
        la2 = MathTex("a", font_size=44).next_to(rect_brace, DOWN, buff=0.1)
        self.play(FadeOut(la), GrowFromCenter(rect_brace), FadeIn(la2))
        res = MathTex(r"S = a \cdot h", font_size=TITLE_SIZE, color=TEXT_COLOR).move_to(RIGHT * 4.3 + UP * 1.4)
        self.play(Write(res))
        self.wait(2)
