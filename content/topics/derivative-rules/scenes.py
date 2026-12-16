from manim import *

from shared.style import *

X = 3.0   # side of the square (scene units)
DX = 0.55


class GrowingSquare(Scene):
    """A square of side x grows by dx: the new area is two strips x·dx and a tiny corner dx², so (x²)′ = 2x."""

    def construct(self):
        corner = np.array([-6.0, -3.0, 0])
        sq = Square(X, color=TEXT_COLOR, stroke_width=3, fill_color=PRIMARY, fill_opacity=0.6).move_to(corner + np.array([X / 2, X / 2, 0]))
        lx = MathTex("x", font_size=40).next_to(sq, DOWN, buff=0.15)
        ly = MathTex("x", font_size=40).next_to(sq, LEFT, buff=0.15)
        area = MathTex("x^2", color=BG_COLOR, font_size=54).move_to(sq)
        self.play(DrawBorderThenFill(sq), Write(lx), Write(ly))
        self.play(Write(area))

        right = Rectangle(width=DX, height=X, stroke_width=2, color=TEXT_COLOR, fill_color=SECONDARY, fill_opacity=0.85)
        right.next_to(sq, RIGHT, buff=0)
        top = Rectangle(width=X, height=DX, stroke_width=2, color=TEXT_COLOR, fill_color=SECONDARY, fill_opacity=0.85)
        top.next_to(sq, UP, buff=0)
        tiny = Square(DX, stroke_width=2, color=TEXT_COLOR, fill_color=HIGHLIGHT, fill_opacity=0.85).next_to(top, RIGHT, buff=0)
        ldx1 = MathTex("dx", color=SECONDARY, font_size=34).next_to(right, DOWN, buff=0.15)
        ldx2 = MathTex("dx", color=SECONDARY, font_size=34).next_to(top, LEFT, buff=0.15)
        self.play(GrowFromEdge(right, LEFT), GrowFromEdge(top, DOWN), FadeIn(ldx1), FadeIn(ldx2), run_time=1.5)
        self.play(FadeIn(tiny))
        lr = MathTex(r"x\,dx", color=BG_COLOR, font_size=30).rotate(PI / 2).move_to(right)
        lt = MathTex(r"x\,dx", color=BG_COLOR, font_size=30).move_to(top)
        self.play(Write(lr), Write(lt))

        steps = VGroup(MathTex(r"d(x^2)", "=", r"2x\,dx", "+", r"dx^2", font_size=BODY_SIZE + 4),
                       MathTex(r"\frac{d(x^2)}{dx}", "=", "2x", "+", "dx", font_size=BODY_SIZE + 4),
                       MathTex(r"(x^2)'", "=", "2x", font_size=TITLE_SIZE))
        steps[0][2].set_color(SECONDARY)
        steps[0][4].set_color(HIGHLIGHT)
        steps[1][2].set_color(SECONDARY)
        steps[1][4].set_color(HIGHLIGHT)
        steps[2][2].set_color(SECONDARY)
        steps.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 3.2 + UP * 1.2)
        self.play(Write(steps[0]))
        self.play(TransformFromCopy(steps[0], steps[1]))
        self.play(Indicate(tiny, color=HIGHLIGHT), Indicate(steps[1][4], color=HIGHLIGHT))
        self.play(FadeOut(tiny), TransformFromCopy(steps[1][:3], steps[2]))

        rules = MathTex(r"(x^n)' = n\,x^{n-1}", color=ACCENT, font_size=BODY_SIZE + 4).next_to(steps, DOWN, buff=0.7).align_to(steps, LEFT)
        self.play(Write(rules))
        self.wait(2)
