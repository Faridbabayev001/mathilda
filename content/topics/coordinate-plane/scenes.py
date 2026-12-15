from manim import *

from shared.style import *

POINTS = [((3, 2), "A", PRIMARY), ((-2, 3), "B", SECONDARY), ((-3, -2), "C", ACCENT), ((2, -1), "D", HIGHLIGHT)]


class PointTravels(Scene):
    """A point walks x steps along the x-axis, then y steps up: its address (x; y)."""

    def construct(self):
        plane = NumberPlane(x_range=[-5, 5, 1], y_range=[-3.5, 3.5, 1], x_length=10, y_length=7,
                            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.35},
                            axis_config={"color": TEXT_COLOR}).shift(LEFT * 1.3)
        nums = VGroup(*[MathTex(str(k), font_size=22, color=MUTED).next_to(plane.c2p(k, 0), DR, buff=0.05)
                        for k in range(-4, 5) if k != 0],
                      *[MathTex(str(k), font_size=22, color=MUTED).next_to(plane.c2p(0, k), DL, buff=0.05)
                        for k in range(-3, 4) if k != 0])
        x_lbl = MathTex("x", color=TEXT_COLOR).next_to(plane.c2p(5, 0), UP, buff=0.1)
        y_lbl = MathTex("y", color=TEXT_COLOR).next_to(plane.c2p(0, 3.5), RIGHT, buff=0.1)
        self.play(Create(plane), FadeIn(nums), Write(x_lbl), Write(y_lbl), run_time=1.5)
        origin = Dot(plane.c2p(0, 0), color=TEXT_COLOR)
        self.play(FadeIn(origin))

        table = VGroup()
        for i, ((x, y), name, color) in enumerate(POINTS):
            dot = Dot(plane.c2p(0, 0), radius=0.12, color=color)
            self.add(dot)
            if i < 2:  # walk slowly for the first points
                self.play(dot.animate.move_to(plane.c2p(x, 0)), run_time=0.8)
                self.play(dot.animate.move_to(plane.c2p(x, y)), run_time=0.8)
            else:
                self.play(dot.animate.move_to(plane.c2p(x, y)), run_time=0.8)
            guides = VGroup(DashedLine(plane.c2p(x, 0), plane.c2p(x, y), color=color),
                            DashedLine(plane.c2p(0, y), plane.c2p(x, y), color=color))
            tag = MathTex(rf"{name}({x};\,{y})", color=color, font_size=36)
            tag.next_to(dot, UR if x > 0 else UL, buff=0.1)
            self.play(Create(guides), Write(tag), run_time=0.6)
            row = MathTex(rf"{name}({x};\,{y})", color=color, font_size=40)
            table.add(row)
        table.arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in table], lag_ratio=0.2))

        quads = VGroup(*[MathTex(t, color=MUTED, font_size=40).move_to(plane.c2p(*p))
                         for t, p in (("I", (4, 3)), ("II", (-4, 3)), ("III", (-4, -3)), ("IV", (4, -3)))])
        self.play(FadeIn(quads))
        self.wait(2)
