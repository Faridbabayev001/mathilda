from manim import *

from shared.style import *

C = LEFT * 3.0 + DOWN * 0.2
R = 2.4
ARC_COLORS = [ACCENT, SECONDARY, PRIMARY, HIGHLIGHT, ACCENT, SECONDARY]


class RadiusWrapped(Scene):
    """The radius is bent onto the circle: the arc it covers defines 1 radian; six and a bit fit around the circle."""

    def construct(self):
        circle = Circle(radius=R, color=MUTED, stroke_width=4).move_to(C)
        center = Dot(C, color=TEXT_COLOR)
        radius = Line(C, C + RIGHT * R, color=ACCENT, stroke_width=7)
        r_lab = MathTex("r", color=ACCENT, font_size=44).next_to(radius, DOWN, buff=0.15)
        self.play(Create(circle), FadeIn(center))
        self.play(Create(radius), Write(r_lab))

        # Lift a copy of the radius to stand on the circle, then bend it onto the circle
        piece = radius.copy()
        self.play(Rotate(piece, PI / 2, about_point=C + RIGHT * R), run_time=1.0)
        piece.generate_target()
        arc1 = Arc(radius=R, start_angle=0, angle=1, arc_center=C, color=ACCENT, stroke_width=9)
        self.play(Transform(piece, arc1), run_time=1.5)
        end = Line(C, C + R * np.array([np.cos(1), np.sin(1), 0]), color=TEXT_COLOR, stroke_width=4)
        ang = Sector(radius=0.7, start_angle=0, angle=1, arc_center=C, color=ACCENT, fill_opacity=0.7, stroke_width=0)
        r_on_arc = MathTex("r", color=ACCENT, font_size=44).move_to(C + (R + 0.4) * np.array([np.cos(0.5), np.sin(0.5), 0]))
        self.play(Create(end), FadeIn(ang), Write(r_on_arc))

        one = MathTex(r"1\ \mathrm{rad}", r"\approx 57{,}3^\circ", font_size=BODY_SIZE + 8).move_to(RIGHT * 3.8 + UP * 2.4)
        one[0].set_color(ACCENT)
        self.play(Write(one))
        self.wait(0.6)

        # Keep wrapping: 6 whole radii and a little bit more
        counter = MathTex("1", color=ACCENT, font_size=TITLE_SIZE).move_to(RIGHT * 3.8 + UP * 0.6)
        self.play(FadeIn(counter))
        arcs = VGroup(piece)
        for k in range(1, 6):
            a = Arc(radius=R, start_angle=k, angle=1, arc_center=C, color=ARC_COLORS[k], stroke_width=9)
            tick = Line(C + (R - 0.15) * np.array([np.cos(k), np.sin(k), 0]),
                        C + (R + 0.15) * np.array([np.cos(k), np.sin(k), 0]), color=TEXT_COLOR, stroke_width=4)
            new_counter = MathTex(str(k + 1), color=ARC_COLORS[k], font_size=TITLE_SIZE).move_to(counter)
            self.play(Create(a), FadeIn(tick), Transform(counter, new_counter), run_time=0.7)
            arcs.add(a)
        rest = Arc(radius=R, start_angle=6, angle=TAU - 6, arc_center=C, color=TEXT_COLOR, stroke_width=9)
        self.play(Create(rest), run_time=0.6)

        full = MathTex(r"2\pi \approx 6{,}28", font_size=TITLE_SIZE).move_to(counter)
        self.play(Transform(counter, full))
        eqs = VGroup(MathTex(r"360^\circ = 2\pi", font_size=BODY_SIZE + 8),
                     MathTex(r"180^\circ = \pi", font_size=BODY_SIZE + 8, color=SECONDARY),
                     MathTex(r"90^\circ = \tfrac{\pi}{2}", font_size=BODY_SIZE + 8, color=PRIMARY))
        eqs.arrange(DOWN, buff=0.35).move_to(RIGHT * 3.8 + DOWN * 1.9)
        half = Arc(radius=R + 0.25, start_angle=0, angle=PI, arc_center=C, color=SECONDARY, stroke_width=5)
        self.play(Write(eqs[0]))
        self.play(Create(half), Write(eqs[1]))
        self.play(Write(eqs[2]))
        self.wait(2)
