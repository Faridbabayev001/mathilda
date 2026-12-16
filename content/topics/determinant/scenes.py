from manim import *

from shared.style import *

M = [[2, 1], [1, 2]]     # det = 3
F = [[0, 1], [1, 0]]     # swap: det = −1, orientation flips


class AreaScales(Scene):
    """The unit square becomes a parallelogram of area |det|; a negative determinant also flips the orientation."""

    def construct(self):
        ghost = NumberPlane(x_range=[-8, 8, 1], y_range=[-5, 5, 1],
                            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.35},
                            axis_config={"stroke_color": MUTED, "stroke_opacity": 0.6})
        plane = NumberPlane(x_range=[-14, 14, 1], y_range=[-10, 10, 1],
                            background_line_style={"stroke_color": PRIMARY, "stroke_width": 1.5, "stroke_opacity": 0.5},
                            faded_line_ratio=1, axis_config={"stroke_color": TEXT_COLOR, "stroke_width": 2})
        self.add(ghost)
        self.play(Create(plane), run_time=1)

        square = Polygon(ORIGIN, RIGHT, RIGHT + UP, UP, stroke_color=ACCENT, stroke_width=3, fill_color=ACCENT, fill_opacity=0.5)
        tips = VGroup(Dot(RIGHT, radius=0.01), Dot(UP, radius=0.01)).set_opacity(0)
        arrows = always_redraw(lambda: VGroup(*[Arrow(ORIGIN, t.get_center(), buff=0, color=c, stroke_width=7,
                                                      max_tip_length_to_length_ratio=0.25)
                                                for t, c in zip(tips, (SECONDARY, HIGHLIGHT))]))
        labels = always_redraw(lambda: VGroup(
            MathTex(r"\vec i", color=SECONDARY, font_size=38).next_to(tips[0].get_center(), DR, buff=0.08),
            MathTex(r"\vec j", color=HIGHLIGHT, font_size=38).next_to(tips[1].get_center(), UL, buff=0.08)))
        self.add(tips)
        self.play(DrawBorderThenFill(square), FadeIn(arrows), FadeIn(labels))
        one = MathTex("1", color=BG_COLOR, font_size=44).move_to([0.5, 0.5, 0])
        self.play(Write(one))
        self.wait(0.5)

        mat = MathTex(r"\det\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} = 2\cdot 2 - 1\cdot 1 = 3", font_size=BODY_SIZE + 2)
        mat.to_corner(UL, buff=0.4).add_background_rectangle(color=BG_COLOR, opacity=0.9, buff=0.15)
        self.add_foreground_mobjects(mat)
        self.play(FadeIn(mat), FadeOut(one))
        self.play(ApplyMatrix(M, VGroup(plane, square, tips)), run_time=2.5)
        three = MathTex("3", color=BG_COLOR, font_size=52).move_to([1.5, 1.5, 0])
        self.play(Write(three))
        self.wait(1)

        # Back to the identity, then a flip: the area stays 1, but i and j swap their order
        inv = np.linalg.inv(np.array(M, dtype=float))
        self.play(FadeOut(three), FadeOut(mat))
        self.play(ApplyMatrix(inv, VGroup(plane, square, tips)), run_time=1.5)
        flip = MathTex(r"\det\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = -1", font_size=BODY_SIZE + 2)
        flip.to_corner(UL, buff=0.4).add_background_rectangle(color=BG_COLOR, opacity=0.9, buff=0.15)
        self.add_foreground_mobjects(flip)
        self.play(FadeIn(flip))
        self.play(ApplyMatrix(F, VGroup(plane, square, tips)), run_time=2)
        self.play(square.animate.set_fill(HIGHLIGHT, 0.5))
        self.wait(2)
