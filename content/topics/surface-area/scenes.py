from manim import *

from shared.style import *

A = 2.0
COLS = [PRIMARY, SECONDARY, ACCENT, HIGHLIGHT, PRIMARY, SECONDARY]


class CubeUnfolds(ThreeDScene):
    """A cube opens up face by face into a flat cross of six squares: surface area = 6a²."""

    def construct(self):
        self.set_camera_orientation(phi=55 * DEGREES, theta=-60 * DEGREES, zoom=0.7)
        o = np.array([-A / 2, -A / 2, -A / 2])
        P = lambda x, y, z: o + A * np.array([x, y, z], dtype=float)

        def face(pts, color):
            return Polygon(*pts, stroke_color=TEXT_COLOR, stroke_width=2, fill_color=color, fill_opacity=0.8)

        bottom = face([P(0, 0, 0), P(1, 0, 0), P(1, 1, 0), P(0, 1, 0)], COLS[0])
        front = face([P(0, 0, 0), P(1, 0, 0), P(1, 0, 1), P(0, 0, 1)], COLS[1])
        top = face([P(0, 0, 1), P(1, 0, 1), P(1, 1, 1), P(0, 1, 1)], COLS[2])
        left = face([P(0, 0, 0), P(0, 1, 0), P(0, 1, 1), P(0, 0, 1)], COLS[3])
        right = face([P(1, 0, 0), P(1, 1, 0), P(1, 1, 1), P(1, 0, 1)], COLS[4])
        back = face([P(0, 1, 0), P(1, 1, 0), P(1, 1, 1), P(0, 1, 1)], COLS[5])
        cube = VGroup(bottom, back, left, right, front, top)
        self.play(FadeIn(cube))
        self.begin_ambient_camera_rotation(rate=0.1)
        self.wait(1)

        # Unfold: top flips over the front's upper edge, then each side lies down around the bottom
        self.play(Rotate(top, PI / 2, axis=RIGHT, about_point=P(0, 0, 1)), run_time=1.3)
        front_group = VGroup(front, top)
        self.play(Rotate(front_group, PI / 2, axis=RIGHT, about_point=P(0, 0, 0)),
                  Rotate(back, -PI / 2, axis=RIGHT, about_point=P(0, 1, 0)), run_time=1.6)
        self.play(Rotate(left, -PI / 2, axis=UP, about_point=P(0, 0, 0)),
                  Rotate(right, PI / 2, axis=UP, about_point=P(1, 0, 0)), run_time=1.6)
        self.stop_ambient_camera_rotation()
        self.move_camera(phi=0, theta=-90 * DEGREES, zoom=0.6, frame_center=DOWN * 1.0, run_time=2)
        f = VGroup(MathTex(r"6 \cdot a^2", font_size=TITLE_SIZE, color=TEXT_COLOR),
                   MathTex(r"a = 2:\;\; 6 \cdot 4 = 24", font_size=40, color=MUTED)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        f.to_corner(UR, buff=0.6)
        self.add_fixed_in_frame_mobjects(f)
        self.play(Write(f))
        self.wait(2)
