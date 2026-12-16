from manim import *

from shared.style import *

F, G = 3.4, 2.4   # sides f and g (scene units)
DF, DG = 0.5, 0.45


class RectangleStrips(Scene):
    """A rectangle with sides f and g grows two thin strips g·df and f·dg; the corner df·dg is negligible."""

    def construct(self):
        corner = np.array([-6.0, -2.8, 0])
        rect = Rectangle(width=F, height=G, color=TEXT_COLOR, stroke_width=3, fill_color=PRIMARY, fill_opacity=0.6)
        rect.move_to(corner + np.array([F / 2, G / 2, 0]))
        lf = MathTex("f", color=PRIMARY, font_size=42).next_to(rect, DOWN, buff=0.15)
        lg = MathTex("g", color=PRIMARY, font_size=42).next_to(rect, LEFT, buff=0.15)
        area = MathTex("f g", color=BG_COLOR, font_size=50).move_to(rect)
        self.play(DrawBorderThenFill(rect), Write(lf), Write(lg))
        self.play(Write(area))

        right = Rectangle(width=DF, height=G, stroke_width=2, color=TEXT_COLOR, fill_color=SECONDARY, fill_opacity=0.85).next_to(rect, RIGHT, buff=0)
        top = Rectangle(width=F, height=DG, stroke_width=2, color=TEXT_COLOR, fill_color=ACCENT, fill_opacity=0.85).next_to(rect, UP, buff=0)
        tiny = Rectangle(width=DF, height=DG, stroke_width=2, color=TEXT_COLOR, fill_color=HIGHLIGHT, fill_opacity=0.85).next_to(top, RIGHT, buff=0)
        ldf = MathTex("df", color=SECONDARY, font_size=34).next_to(right, DOWN, buff=0.15)
        ldg = MathTex("dg", color=ACCENT, font_size=34).next_to(top, LEFT, buff=0.15)
        self.play(GrowFromEdge(right, LEFT), FadeIn(ldf), run_time=1.2)
        self.play(GrowFromEdge(top, DOWN), FadeIn(ldg), run_time=1.2)
        self.play(FadeIn(tiny))
        lr = MathTex(r"g\,df", color=BG_COLOR, font_size=30).rotate(PI / 2).move_to(right)
        lt = MathTex(r"f\,dg", color=BG_COLOR, font_size=30).move_to(top)
        self.play(Write(lr), Write(lt))

        steps = VGroup(MathTex(r"d(fg)", "=", r"g\,df", "+", r"f\,dg", "+", r"df\,dg", font_size=BODY_SIZE + 2),
                       MathTex(r"(fg)'", "=", r"f'g", "+", r"fg'", font_size=TITLE_SIZE))
        for i, c in ((2, SECONDARY), (4, ACCENT), (6, HIGHLIGHT)):
            steps[0][i].set_color(c)
        steps[1][2].set_color(SECONDARY)
        steps[1][4].set_color(ACCENT)
        steps.arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to(RIGHT * 3.2 + UP * 0.8)
        self.play(Write(steps[0]))
        self.play(Indicate(tiny, color=HIGHLIGHT), Indicate(steps[0][6], color=HIGHLIGHT))
        self.play(FadeOut(tiny), steps[0][5:].animate.set_opacity(0.3))
        self.play(TransformFromCopy(steps[0][:5], steps[1]))

        ex = MathTex(r"(x\sin x)' = \sin x + x\cos x", color=MUTED, font_size=BODY_SIZE).next_to(steps, DOWN, buff=0.8).align_to(steps, LEFT)
        self.play(FadeIn(ex))
        self.wait(2)
