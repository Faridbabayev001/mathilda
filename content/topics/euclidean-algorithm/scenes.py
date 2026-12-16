from manim import *

from shared.style import *

W0, H0 = 46, 18
U = 0.25
COLORS = [PRIMARY, SECONDARY, HIGHLIGHT, ACCENT]


class CutSquares(Scene):
    """Cut the largest possible squares off a 46×18 rectangle, again and again; the last square side is the GCD, 2."""

    def construct(self):
        origin = np.array([-5.75, -3.6, 0])
        rect = Rectangle(width=W0 * U, height=H0 * U, color=TEXT_COLOR, stroke_width=3).move_to(origin + np.array([W0 * U / 2, H0 * U / 2, 0]))
        lw = MathTex("46", font_size=34).next_to(rect, DOWN, buff=0.12)
        lh = MathTex("18", font_size=34).next_to(rect, LEFT, buff=0.12)
        self.play(Create(rect), FadeIn(lw), FadeIn(lh))

        steps = VGroup()
        x0, y0, w, h, horizontal = 0.0, 0.0, W0, H0, True  # current rectangle (lower-left corner, size)
        step = 0
        while w and h:
            side = min(w, h)
            q, r = divmod(max(w, h), side)
            color = COLORS[step % len(COLORS)]
            squares = VGroup()
            for k in range(q):
                if w >= h:
                    pos = (x0 + k * side, y0)
                else:
                    pos = (x0, y0 + h - (k + 1) * side)
                sq = Square(side * U, stroke_color=BG_COLOR, stroke_width=2, fill_color=color, fill_opacity=0.8)
                sq.move_to(origin + np.array([(pos[0] + side / 2) * U, (pos[1] + side / 2) * U, 0]))
                squares.add(sq)
            eq = MathTex(rf"{max(w, h)} = {q}\cdot {side} + {r}", color=color, font_size=36)
            steps.add(eq)
            steps.arrange_in_grid(cols=2, buff=(1.0, 0.3), flow_order="dr", col_alignments="ll").to_edge(UP, buff=0.4)
            self.play(LaggedStart(*[FadeIn(s, scale=0.9) for s in squares], lag_ratio=0.15), Write(eq), run_time=1.2 if q < 4 else 1.6)
            self.wait(0.3)
            if w >= h:
                x0, w = x0 + q * side, r
            else:
                h = r
            step += 1

        res = MathTex(r"(46, 18) = (18, 10) = (10, 8) = (8, 2) = 2", color=ACCENT, font_size=BODY_SIZE)
        res.next_to(steps, DOWN, buff=0.4)
        self.play(Write(res))
        self.wait(2)
