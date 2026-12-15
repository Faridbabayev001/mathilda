from manim import *

from shared.style import *


class ShiftStretchReflect(Scene):
    """Starting from y = x², shift right, shift up, stretch, then reflect; a ghost of the original stays."""

    def construct(self):
        axes = Axes(x_range=[-4, 5, 1], y_range=[-4, 6, 1], x_length=7.2, y_length=7, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.6)
        self.play(Create(axes))
        h, k, a = ValueTracker(0), ValueTracker(0), ValueTracker(1)
        f = lambda x: a.get_value() * (x - h.get_value()) ** 2 + k.get_value()

        def rng(fn):
            xs = np.linspace(-4, 5, 901)
            ok = [x for x in xs if -4 <= fn(x) <= 6]
            return [min(ok), max(ok)]

        ghost = axes.plot(lambda x: x**2, x_range=rng(lambda x: x**2), color=MUTED, stroke_width=3, stroke_opacity=0.6)
        curve = always_redraw(lambda: axes.plot(f, x_range=rng(f), color=PRIMARY, stroke_width=5))
        self.play(Create(ghost))
        self.add(curve)

        def lab(tex):
            return MathTex(tex, font_size=TITLE_SIZE - 6).next_to(axes, RIGHT, buff=0.6).to_edge(UP, buff=0.8)

        lbl = lab("y = x^2")
        self.play(Write(lbl))
        steps = [
            (h, 2, "y = (x - 2)^2", r"\rightarrow", SECONDARY),
            (k, 1, "y = (x - 2)^2 + 1", r"\uparrow", ACCENT),
            (a, 2, "y = 2(x - 2)^2 + 1", r"\updownarrow", HIGHLIGHT),
            (a, -1, "y = -(x - 2)^2 + 1", r"\leftrightarrow", PRIMARY),
        ]
        notes = VGroup()
        texts = [r"x \to x - 2", r"y + 1", r"y \cdot 2", r"y \cdot (-1)"]
        for (tr, val, tex, arrow, color), note in zip(steps, texts):
            new = lab(tex)
            n = MathTex(note, color=color, font_size=42)
            if notes:
                n.next_to(notes[-1], DOWN, buff=0.35, aligned_edge=LEFT)
            else:
                n.next_to(new, DOWN, buff=0.8).align_to(new, LEFT)
            notes.add(n)
            self.play(tr.animate.set_value(val), FadeOut(lbl, shift=UP * 0.2), FadeIn(new, shift=UP * 0.2),
                      FadeIn(n), run_time=1.8)
            lbl = new
            self.wait(0.6)
        self.wait(1.5)
