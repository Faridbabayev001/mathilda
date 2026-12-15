from manim import *

from shared.style import *

COLORS = [PRIMARY, SECONDARY, ACCENT, HIGHLIGHT]


class HalvesFillSquare(Scene):
    """1/2 + 1/4 + 1/8 + … fills a unit square: each piece is half of what is left, so the sum tends to 1."""

    def construct(self):
        side = 5.6
        frame = Square(side, color=TEXT_COLOR, stroke_width=4).to_edge(LEFT, buff=0.9)
        self.play(Create(frame))
        one = MathTex("1", font_size=40, color=MUTED).next_to(frame, DOWN, buff=0.15)
        self.add(one)

        x0, y0 = frame.get_corner(DL)[:2]
        w, h = side, side
        x, y = x0, y0
        pieces = VGroup()
        terms = VGroup()
        sums = [r"\tfrac12", r"\tfrac34", r"\tfrac78", r"\tfrac{15}{16}", r"\tfrac{31}{32}", r"\tfrac{63}{64}"]
        total = None
        for k in range(1, 9):
            if k % 2:  # cut vertically: take the left half
                pw, ph = w / 2, h
                piece = Rectangle(width=pw, height=ph).move_to([x + pw / 2, y + ph / 2, 0])
                x += pw
                w /= 2
            else:  # cut horizontally: take the bottom half
                pw, ph = w, h / 2
                piece = Rectangle(width=pw, height=ph).move_to([x + pw / 2, y + ph / 2, 0])
                y += ph
                h /= 2
            piece.set_stroke(BG_COLOR, 2).set_fill(COLORS[(k - 1) % 4], 0.85)
            pieces.add(piece)
            anims = [FadeIn(piece, scale=0.8)]
            if k <= 6:
                lab = MathTex(rf"\tfrac{{1}}{{{2**k}}}", font_size=max(48 - 6 * k, 22), color=BG_COLOR).move_to(piece)
                if k <= 4:
                    anims.append(FadeIn(lab))
                    pieces.add(lab)
                t = MathTex(rf"\frac{{1}}{{{2**k}}}", font_size=40, color=COLORS[(k - 1) % 4])
                terms.add(t)
                new_total = MathTex(r"= " + sums[k - 1], font_size=48)
                anims.append(FadeIn(t))
                if total is None:
                    total = new_total
                    anims.append(FadeIn(total))
                else:
                    anims.append(Transform(total, new_total))
                plus = VGroup(*[mob for pair in zip(terms, [MathTex("+", font_size=40) for _ in terms]) for mob in pair])[:-1]
                row = VGroup(*plus, MathTex(r"+ \dots", font_size=40)).arrange(RIGHT, buff=0.12)
                row.next_to(frame, RIGHT, buff=0.6).shift(UP * 1.6)
                new_total.next_to(row, DOWN, buff=0.5).align_to(row, LEFT)
                total.next_to(row, DOWN, buff=0.5).align_to(row, LEFT) if total is new_total else None
            self.play(*anims, run_time=0.7 if k < 5 else 0.35)
            if k <= 6:
                self.remove(*[m for m in self.mobjects if isinstance(m, MathTex) and m not in (one, total) and m not in pieces])
                self.add(row)
        limit = MathTex(r"\frac12 + \frac14 + \frac18 + \dots = 1", font_size=TITLE_SIZE - 10, color=ACCENT)
        limit.next_to(frame, RIGHT, buff=0.6).shift(DOWN * 1.2)
        formula = MathTex(r"S = \frac{b_1}{1 - q}", font_size=48, color=PRIMARY).next_to(limit, DOWN, buff=0.6).align_to(limit, LEFT)
        self.play(Write(limit))
        self.play(Write(formula))
        self.wait(2)
