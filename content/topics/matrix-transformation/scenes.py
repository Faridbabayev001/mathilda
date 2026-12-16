from manim import *

from shared.style import *

M = [[2, 1], [0, 1]]   # columns: where i and j land
R = [[0, -1], [1, 0]]  # rotation by 90°


def grid():
    return NumberPlane(x_range=[-14, 14, 1], y_range=[-10, 10, 1],
                       background_line_style={"stroke_color": PRIMARY, "stroke_width": 2, "stroke_opacity": 0.7},
                       faded_line_ratio=1, axis_config={"stroke_color": TEXT_COLOR, "stroke_width": 2})


class GridWarps(Scene):
    """The matrix moves i and j to its columns; the whole grid follows, lines stay straight and parallel."""

    def construct(self):
        ghost = NumberPlane(x_range=[-8, 8, 1], y_range=[-5, 5, 1],
                            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.35},
                            axis_config={"stroke_color": MUTED, "stroke_opacity": 0.6})
        plane = grid()
        self.add(ghost)
        self.play(Create(plane), run_time=1.5)

        # Invisible tips: the arrows are redrawn from them, so the arrow heads are never skewed
        tips = VGroup(Dot(RIGHT, radius=0.01), Dot(UP, radius=0.01), Dot(RIGHT + UP, radius=0.01)).set_opacity(0)
        colors = [SECONDARY, HIGHLIGHT, ACCENT]
        arrows = always_redraw(lambda: VGroup(*[Arrow(ORIGIN, t.get_center(), buff=0, color=c, stroke_width=7,
                                                      max_tip_length_to_length_ratio=0.25)
                                                for t, c in zip(tips, colors)]))
        self.add(tips)
        self.play(FadeIn(arrows))

        mat = MathTex(r"\begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}", font_size=TITLE_SIZE)
        mat[0][1].set_color(SECONDARY)
        mat[0][3].set_color(SECONDARY)
        mat[0][2].set_color(HIGHLIGHT)
        mat[0][4].set_color(HIGHLIGHT)
        mat.to_corner(UL, buff=0.4).add_background_rectangle(color=BG_COLOR, opacity=0.9, buff=0.15)
        self.add_foreground_mobjects(mat)
        self.play(FadeIn(mat))
        self.play(ApplyMatrix(M, VGroup(plane, tips)), run_time=3)
        self.wait(0.5)

        res = MathTex(r"\begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 3 \\ 1 \end{pmatrix}",
                      font_size=BODY_SIZE).to_corner(DL, buff=0.4).add_background_rectangle(color=BG_COLOR, opacity=0.9, buff=0.15)
        self.add_foreground_mobjects(res)
        self.play(FadeIn(res))
        self.wait(1.5)

        # A second transformation: rotation by 90°
        rot = MathTex(r"\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}", font_size=TITLE_SIZE - 6).to_corner(UR, buff=0.4)
        rot.add_background_rectangle(color=BG_COLOR, opacity=0.9, buff=0.15)
        self.add_foreground_mobjects(rot)
        self.play(FadeOut(res), FadeIn(rot))
        self.play(ApplyMatrix(R, VGroup(plane, tips)), run_time=2.5)
        self.wait(2)
