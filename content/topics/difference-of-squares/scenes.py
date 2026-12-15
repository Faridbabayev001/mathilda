from manim import *

from shared.style import *

A, B = 3.4, 1.3


class CutAndSlide(Scene):
    """a² − b² is an L-shape; one piece turns and slides to form an (a + b) × (a − b) rectangle."""

    def construct(self):
        o = LEFT * 4.8 + DOWN * 1.4

        def at(x, y):
            return o + RIGHT * x + UP * y

        big = Polygon(at(0, 0), at(A, 0), at(A, A), at(0, A), color=TEXT_COLOR, fill_color=PRIMARY, fill_opacity=0.5)
        lbl_a = MathTex("a", color=PRIMARY).next_to(big, DOWN)
        self.play(DrawBorderThenFill(big), Write(lbl_a))
        corner = Polygon(at(A - B, A - B), at(A, A - B), at(A, A), at(A - B, A), color=HIGHLIGHT, fill_color=HIGHLIGHT, fill_opacity=0.7)
        lbl_b = MathTex("b", color=HIGHLIGHT).next_to(corner, RIGHT)
        self.play(FadeIn(corner), Write(lbl_b))

        f1 = MathTex("a^2", "-", "b^2", font_size=TITLE_SIZE).move_to(RIGHT * 3.4 + UP * 2.2)
        f1[0].set_color(PRIMARY)
        f1[2].set_color(HIGHLIGHT)
        self.play(Write(f1))
        self.play(FadeOut(corner), FadeOut(lbl_b), FadeOut(big))

        # The L-shape as two rectangles
        bottom = Polygon(at(0, 0), at(A, 0), at(A, A - B), at(0, A - B), color=TEXT_COLOR, fill_color=SECONDARY, fill_opacity=0.6)
        top = Polygon(at(0, A - B), at(A - B, A - B), at(A - B, A), at(0, A), color=TEXT_COLOR, fill_color=ACCENT, fill_opacity=0.6)
        self.add(bottom, top)
        self.wait(0.8)

        # Turn the top piece and attach it to the right end of the bottom piece
        target = Polygon(at(A, 0), at(A + B, 0), at(A + B, A - B), at(A, A - B), color=TEXT_COLOR, fill_color=ACCENT, fill_opacity=0.6)
        self.play(Rotate(top, -PI / 2), run_time=0.8)
        self.play(top.animate.move_to(target.get_center()), FadeOut(lbl_a), run_time=1.2)

        rect = VGroup(bottom, top)
        br_w = Brace(rect, DOWN, color=TEXT_COLOR)
        w = MathTex("a", "+", "b", font_size=44).next_to(br_w, DOWN, buff=0.1)
        w[0].set_color(PRIMARY)
        w[2].set_color(HIGHLIGHT)
        br_h = Brace(rect, LEFT, color=TEXT_COLOR)
        h = MathTex("a", "-", "b", font_size=44).next_to(br_h, LEFT, buff=0.1)
        h[0].set_color(PRIMARY)
        h[2].set_color(HIGHLIGHT)
        self.play(GrowFromCenter(br_w), Write(w), GrowFromCenter(br_h), Write(h))

        f2 = MathTex("a^2", "-", "b^2", "=", "(a+b)(a-b)", font_size=TITLE_SIZE).move_to(RIGHT * 3.2 + UP * 2.2)
        f2[0].set_color(PRIMARY)
        f2[2].set_color(HIGHLIGHT)
        self.play(TransformMatchingTex(f1, f2))
        example = MathTex(r"21^2 - 19^2 = 40 \cdot 2 = 80", font_size=BODY_SIZE, color=MUTED).next_to(f2, DOWN, buff=0.7)
        self.play(FadeIn(example))
        self.wait(2)
