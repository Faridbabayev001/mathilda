from manim import *

from shared.style import *

V = np.array([2.0, 1.0, 0])


def fmt(v: float, d: int = 1) -> str:
    """A decimal with a comma: 1{,}5."""
    s = f"{v:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace(".", "{,}")


class StretchAndFlip(Scene):
    """k·a: the arrow stretches for k > 1, shrinks for 0 < k < 1, and flips direction for k < 0."""

    def construct(self):
        grid = NumberPlane(x_range=[-7.5, 7.5, 1], y_range=[-4.5, 4.5, 1],
                           background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.35},
                           axis_config={"stroke_color": MUTED, "stroke_opacity": 0.8})
        self.add(grid)
        O = np.array([-1.0, -0.5, 0])
        line = DashedLine(O - V * 3.3, O + V * 3.3, color=MUTED, stroke_width=2)
        a = Arrow(O, O + V, buff=0, color=ACCENT, stroke_width=5, max_tip_length_to_length_ratio=0.25).set_opacity(0.6)
        la = MathTex(r"\vec a", color=ACCENT, font_size=44).next_to(a.get_center(), UP, buff=0.25)
        self.play(Create(line), GrowArrow(a), Write(la))

        k = ValueTracker(1.0)

        def scaled():
            kv = k.get_value()
            col = SECONDARY if kv >= 0 else HIGHLIGHT
            end = O + kv * V
            if abs(kv) < 0.05:
                return Dot(O, color=col, radius=0.08)
            return Arrow(O, end, buff=0, color=col, stroke_width=8, max_tip_length_to_length_ratio=0.25 / max(abs(kv), 1))

        ka = always_redraw(scaled)
        lab = always_redraw(lambda: MathTex(rf"{fmt(k.get_value())}\,\vec a", color=SECONDARY if k.get_value() >= 0 else HIGHLIGHT,
                                            font_size=44).next_to(O + k.get_value() * V, DR if k.get_value() >= 0 else UL, buff=0.15))
        readout = always_redraw(lambda: MathTex(rf"k = {fmt(k.get_value())}", font_size=TITLE_SIZE - 6,
                                                color=SECONDARY if k.get_value() >= 0 else HIGHLIGHT).to_corner(UL, buff=0.5)
                                .add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.1))
        self.play(FadeIn(ka), FadeIn(lab), FadeIn(readout))
        for v in (2.0, 3.0, 0.5, 0.0, -1.0, -2.5, 1.0):
            self.play(k.animate.set_value(v), run_time=1.3)
            self.wait(0.35)

        rule = VGroup(MathTex(r"|k\vec a| = |k|\cdot|\vec a|", font_size=BODY_SIZE),
                      MathTex(r"k < 0:\ \ k\vec a \uparrow\downarrow \vec a", color=HIGHLIGHT, font_size=BODY_SIZE))
        rule.arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_corner(DR, buff=0.5)
        rule.add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.15)
        self.play(FadeIn(rule))
        self.wait(2)
