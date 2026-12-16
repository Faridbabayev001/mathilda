from manim import *

from shared.style import *


def make_plane(xr, yr, unit):
    return ComplexPlane(
        x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
        x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
        background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.35},
        axis_config={"stroke_color": TEXT_COLOR, "stroke_width": 2},
    )


class HeadToTail(Scene):
    """(1 + 2i) + (3 + i): the second arrow moves to the tip of the first; real and imaginary parts add separately."""

    def construct(self):
        plane = make_plane((-1, 5), (-1, 4), 1.2).shift(LEFT * 3.1 + DOWN * 0.2)
        o = plane.n2p(0)
        self.play(Create(plane))

        z1, z2 = 1 + 2j, 3 + 1j
        a1 = Arrow(o, plane.n2p(z1), buff=0, color=PRIMARY, stroke_width=6)
        a2 = Arrow(o, plane.n2p(z2), buff=0, color=SECONDARY, stroke_width=6)
        l1 = MathTex("1+2i", font_size=34, color=PRIMARY).next_to(plane.n2p(z1), LEFT, buff=0.12)
        l2 = MathTex("3+i", font_size=34, color=SECONDARY).next_to(plane.n2p(z2), DR, buff=0.08)
        self.play(GrowArrow(a1), Write(l1))
        self.play(GrowArrow(a2), Write(l2))

        f = MathTex("(", "1", "+", "2i", ")", "+", "(", "3", "+", "i", ")", font_size=46).move_to(RIGHT * 3.7 + UP * 2.6)
        for k in (1, 3):
            f[k].set_color(PRIMARY)
        for k in (7, 9):
            f[k].set_color(SECONDARY)
        self.play(Write(f))

        # head to tail
        moved = a2.copy()
        self.play(moved.animate.shift(plane.n2p(z1) - o), run_time=1.5)
        s = z1 + z2
        a3 = Arrow(o, plane.n2p(s), buff=0, color=ACCENT, stroke_width=7)
        l3 = MathTex("4+3i", font_size=36, color=ACCENT).next_to(plane.n2p(s), UR, buff=0.1)
        self.play(GrowArrow(a3), Write(l3))

        # the other route: parallelogram
        moved1 = a1.copy().set_opacity(0.6)
        self.play(moved1.animate.shift(plane.n2p(z2) - o), run_time=1.2)
        self.wait(0.4)

        # parts add separately
        rx = VGroup(
            Line(o, plane.n2p(1), color=PRIMARY, stroke_width=8),
            Line(plane.n2p(1), plane.n2p(4), color=SECONDARY, stroke_width=8),
        ).shift(DOWN * 0.0)
        ry = VGroup(
            Line(plane.n2p(4), plane.n2p(4 + 2j), color=PRIMARY, stroke_width=8),
            Line(plane.n2p(4 + 2j), plane.n2p(4 + 3j), color=SECONDARY, stroke_width=8),
        )
        re = MathTex("1", "+", "3", "=", "4", font_size=44).next_to(f, DOWN, buff=0.6)
        re[0].set_color(PRIMARY)
        re[2].set_color(SECONDARY)
        re[4].set_color(ACCENT)
        im = MathTex("2", "+", "1", "=", "3", font_size=44).next_to(re, DOWN, buff=0.4)
        im[0].set_color(PRIMARY)
        im[2].set_color(SECONDARY)
        im[4].set_color(ACCENT)
        self.play(Create(rx), Write(re), run_time=1.2)
        self.play(Create(ry), Write(im), run_time=1.2)
        res = MathTex("=", "4", "+", "3i", font_size=52, color=ACCENT).next_to(im, DOWN, buff=0.6)
        self.play(Write(res))
        self.play(Circumscribe(res, color=ACCENT))
        self.wait(1.5)
