from manim import *

from shared.style import *

W, H, U = 5, 3, 0.8


class OutlineAndInside(Scene):
    """A 5 × 3 rectangle: its outline unrolls into a line of 16 units; its inside fills with 15 unit squares."""

    def construct(self):
        O = np.array([-6.0, -0.6, 0])
        rect = Rectangle(width=W * U, height=H * U, color=TEXT_COLOR, stroke_width=5).move_to(O + np.array([W * U / 2, H * U / 2, 0]))
        self.play(Create(rect))
        lw = MathTex("5", font_size=40).next_to(rect, DOWN, buff=0.15)
        lh = MathTex("3", font_size=40).next_to(rect, LEFT, buff=0.15)
        self.play(FadeIn(lw), FadeIn(lh))

        # Perimeter: the outline unrolls into a straight segment
        corners = [O, O + RIGHT * W * U, O + RIGHT * W * U + UP * H * U, O + UP * H * U]
        sides = VGroup(*[Line(corners[i], corners[(i + 1) % 4], color=c, stroke_width=8)
                         for i, c in enumerate((PRIMARY, SECONDARY, PRIMARY, SECONDARY))])
        self.play(Create(sides), run_time=1.2)
        start = np.array([-6.0, -2.6, 0])
        lens = [W, H, W, H]
        targets, x = [], 0
        for ln in lens:
            targets.append(Line(start + RIGHT * x * U * 0.75, start + RIGHT * (x + ln) * U * 0.75))
            x += ln
        moved = sides.copy()
        for m, t in zip(moved, targets):
            t.set_color(m.get_color()).set_stroke(width=8)
        self.play(*[Transform(m, t) for m, t in zip(moved, targets)], run_time=1.8)
        pt = MathTex(r"P = 5 + 3 + 5 + 3 = 16", font_size=44).next_to(moved, DOWN, buff=0.25).align_to(moved, LEFT)
        self.play(Write(pt))

        # Area: fill with unit squares
        cells = VGroup(*[Square(U, stroke_width=2, color=BG_COLOR, fill_color=ACCENT, fill_opacity=0.85)
                         .move_to(O + np.array([(i + 0.5) * U, (j + 0.5) * U, 0])) for j in range(H) for i in range(W)])
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in cells], lag_ratio=0.06), run_time=2)
        at = MathTex(r"S = 5 \cdot 3 = 15", font_size=TITLE_SIZE - 6, color=ACCENT).move_to(RIGHT * 3.6 + UP * 1.0)
        unit = VGroup(Square(0.5, stroke_width=2, color=BG_COLOR, fill_color=ACCENT, fill_opacity=0.85),
                      MathTex("= 1", font_size=40)).arrange(RIGHT, buff=0.2).next_to(at, UP, buff=0.6).align_to(at, LEFT)
        self.play(FadeIn(unit), Write(at))
        self.wait(2)
