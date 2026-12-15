from manim import *

from shared.style import *


def dec(text, **kw):
    """A decimal written with a comma: dec("0,37")."""
    return MathTex(text.replace(",", "{,}"), **kw)


class ZoomNumberLine(Scene):
    """0,37 on the number line: between 0,3 and 0,4, then 7 hundredths further."""

    def construct(self):
        top = NumberLine(x_range=[0, 1, 0.1], length=11, color=TEXT_COLOR).shift(UP * 1.6)
        top_lbl = VGroup(*[dec(f"0,{k}" if k < 10 else "1", font_size=26, color=TEXT_COLOR).next_to(top.n2p(k / 10), DOWN)
                           for k in range(11)])
        top_lbl[0].become(MathTex("0", font_size=26, color=TEXT_COLOR).next_to(top.n2p(0), DOWN))
        self.play(Create(top), FadeIn(top_lbl), run_time=1.5)

        seg = Line(top.n2p(0.3), top.n2p(0.4), color=ACCENT, stroke_width=10)
        self.play(Create(seg), top_lbl[3].animate.set_color(ACCENT), top_lbl[4].animate.set_color(ACCENT))

        bottom = NumberLine(x_range=[0.3, 0.4, 0.01], length=11, color=ACCENT).shift(DOWN * 1.0)
        bottom_lbl = VGroup(*[dec(f"0,{30 + k}" if k < 10 else "0,4", font_size=24, color=TEXT_COLOR)
                              .next_to(bottom.n2p(0.3 + k / 100), DOWN) for k in range(11)])
        bottom_lbl[0].become(dec("0,3", font_size=24, color=ACCENT).next_to(bottom.n2p(0.3), DOWN))
        bottom_lbl[10].set_color(ACCENT)
        zoom = VGroup(DashedLine(top.n2p(0.3), bottom.n2p(0.3), color=MUTED),
                      DashedLine(top.n2p(0.4), bottom.n2p(0.4), color=MUTED))
        self.play(Create(zoom), TransformFromCopy(seg, bottom), run_time=1.5)
        self.play(FadeIn(bottom_lbl))

        dot = Dot(bottom.n2p(0.3), radius=0.12, color=HIGHLIGHT)
        self.play(FadeIn(dot))
        self.play(dot.animate.move_to(bottom.n2p(0.37)), run_time=1.5)
        self.play(bottom_lbl[7].animate.set_color(HIGHLIGHT).scale(1.4))
        top_dot = Dot(top.n2p(0.37), radius=0.09, color=HIGHLIGHT)
        self.play(TransformFromCopy(dot, top_dot))

        formula = MathTex("0{,}37", "=", r"\frac{3}{10}", "+", r"\frac{7}{100}", "=", r"\frac{37}{100}", font_size=TITLE_SIZE)
        formula[0].set_color(HIGHLIGHT)
        formula[2].set_color(ACCENT)
        formula[4].set_color(SECONDARY)
        formula[6].set_color(HIGHLIGHT)
        formula.to_edge(DOWN, buff=0.5)
        self.play(Write(formula))
        self.wait(2)
