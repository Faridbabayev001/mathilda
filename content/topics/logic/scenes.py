from manim import *

from shared.style import *

ROWS = [(1, 1), (1, 0), (0, 1), (0, 0)]
COLS = [
    (r"A \land B", lambda a, b: a and b, PRIMARY),
    (r"A \lor B", lambda a, b: a or b, SECONDARY),
    (r"A \Rightarrow B", lambda a, b: (not a) or b, ACCENT),
    (r"\lnot A", lambda a, b: not a, HIGHLIGHT),
]
CW, CH = 1.75, 0.8


class TruthTables(Scene):
    """Truth tables for and, or, implies and not: each column lights the rows where the statement is true."""

    def construct(self):
        x0, y0 = -5.4, 2.2
        cell = lambda c, r: np.array([x0 + c * CW, y0 - r * CH, 0])
        heads = VGroup(MathTex("A", font_size=42), MathTex("B", font_size=42))
        for c, h in enumerate(heads):
            h.move_to(cell(c, 0))
        rule = Line(cell(0, 0.5) + LEFT * CW / 2, cell(5, 0.5) + RIGHT * CW / 2, color=MUTED, stroke_width=2)
        sep = Line(cell(1.5, -0.4), cell(1.5, 4.5), color=MUTED, stroke_width=2)
        vals = VGroup()
        for r, (a, b) in enumerate(ROWS, start=1):
            vals.add(MathTex(str(a), font_size=40).move_to(cell(0, r)), MathTex(str(b), font_size=40).move_to(cell(1, r)))
        self.play(FadeIn(heads), Create(rule), Create(sep), LaggedStart(*[FadeIn(v) for v in vals], lag_ratio=0.05))

        for c, (tex, f, color) in enumerate(COLS, start=2):
            head = MathTex(tex, color=color, font_size=40).move_to(cell(c, 0))
            self.play(Write(head), run_time=0.6)
            col = VGroup()
            for r, (a, b) in enumerate(ROWS, start=1):
                v = int(bool(f(a, b)))
                bg = Rectangle(width=CW * 0.9, height=CH * 0.85, stroke_width=0, fill_color=color, fill_opacity=0.75 if v else 0.0)
                bg.move_to(cell(c, r))
                t = MathTex(str(v), font_size=40, color=BG_COLOR if v else MUTED).move_to(cell(c, r))
                col.add(VGroup(bg, t))
            self.play(LaggedStart(*[FadeIn(x, scale=0.8) for x in col], lag_ratio=0.2), run_time=1.2)
            self.wait(0.3)

        # De Morgan, checked row by row
        dm = MathTex(r"\lnot(A \land B) \equiv \lnot A \lor \lnot B", font_size=BODY_SIZE + 2).to_edge(DOWN, buff=0.6)
        self.play(Write(dm))
        self.wait(2)
