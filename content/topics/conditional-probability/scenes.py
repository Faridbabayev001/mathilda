from manim import *

from shared.style import *

PA = 0.4          # P(A)
PB_A = 0.5        # P(B | A)
PB_NA = 0.25      # P(B | not A)
W, H = 6.0, 5.0   # the whole square of probability 1


class AreaModel(Scene):
    """A square of area 1 split into A and not A, then into B; knowing B, only the B strip remains: P(A|B) = 0,2 / 0,35."""

    def construct(self):
        O = np.array([-6.3, -2.8, 0])
        rect = lambda x0, y0, w, h, c, op: Rectangle(width=w, height=h, stroke_color=BG_COLOR, stroke_width=3,
                                                     fill_color=c, fill_opacity=op).move_to(O + np.array([x0 + w / 2, y0 + h / 2, 0]))
        whole = rect(0, 0, W, H, MUTED, 0.2)
        one = MathTex("1", font_size=48).move_to(whole)
        self.play(FadeIn(whole), Write(one))
        self.play(FadeOut(one))

        a_col = rect(0, 0, W * PA, H, PRIMARY, 0.35)
        na_col = rect(W * PA, 0, W * (1 - PA), H, MUTED, 0.2)
        la = MathTex("A", r"\;0{,}4", color=PRIMARY, font_size=36).next_to(a_col, UP, buff=0.12)
        lna = MathTex(r"\bar A", r"\;0{,}6", font_size=36).next_to(na_col, UP, buff=0.12)
        self.play(FadeIn(a_col), FadeIn(na_col), Write(la), Write(lna))

        ab = rect(0, 0, W * PA, H * PB_A, ACCENT, 0.85)
        nab = rect(W * PA, 0, W * (1 - PA), H * PB_NA, ACCENT, 0.5)
        lab = MathTex(r"0{,}2", color=BG_COLOR, font_size=40).move_to(ab)
        lnab = MathTex(r"0{,}15", color=BG_COLOR, font_size=40).move_to(nab)
        lb = MathTex("B", color=ACCENT, font_size=40).next_to(VGroup(ab, nab), LEFT, buff=0.2).align_to(ab, DOWN).shift(UP * 0.5)
        self.play(GrowFromEdge(ab, DOWN), GrowFromEdge(nab, DOWN), Write(lb))
        self.play(Write(lab), Write(lnab))
        self.wait(0.6)

        # Given B: everything outside B is gone
        self.play(FadeOut(a_col), FadeOut(na_col), FadeOut(whole), FadeOut(la), FadeOut(lna), run_time=1.2)
        brace = Brace(VGroup(ab, nab), DOWN, color=ACCENT)
        lbb = MathTex(r"P(B) = 0{,}2 + 0{,}15 = 0{,}35", color=ACCENT, font_size=34).next_to(brace, DOWN, buff=0.1)
        self.play(GrowFromCenter(brace), Write(lbb))
        self.play(Indicate(ab, color=PRIMARY))

        law = MathTex(r"P(A \mid B) = \frac{P(A \cap B)}{P(B)}", font_size=BODY_SIZE + 4).to_corner(UR, buff=0.5)
        val = MathTex(r"= \frac{0{,}2}{0{,}35} = \frac{4}{7} \approx 0{,}57", color=PRIMARY, font_size=BODY_SIZE + 2)
        val.next_to(law, DOWN, buff=0.4).align_to(law, LEFT).shift(RIGHT * 1.2)
        before = MathTex(r"P(A) = 0{,}4", color=MUTED, font_size=BODY_SIZE).next_to(val, DOWN, buff=0.5).align_to(val, LEFT)
        self.play(Write(law))
        self.play(Write(val))
        self.play(FadeIn(before))
        self.wait(2)
