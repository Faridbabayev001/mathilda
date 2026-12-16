from manim import *

from shared.style import *

# (value, position, parent index); a prime leaf is circled
NODES = [
    ("360", (-2.6, 3.0), None),
    ("36", (-4.4, 1.6), 0), ("10", (-0.8, 1.6), 0),
    ("6", (-5.4, 0.2), 1), ("6", (-3.4, 0.2), 1), ("2", (-1.6, 0.2), 2), ("5", (0.0, 0.2), 2),
    ("2", (-6.0, -1.2), 3), ("3", (-4.9, -1.2), 3), ("2", (-3.9, -1.2), 4), ("3", (-2.8, -1.2), 4),
]
PRIMES = {"2": PRIMARY, "3": SECONDARY, "5": HIGHLIGHT}


class FactorTree(Scene):
    """360 splits into factors until only primes are left: 360 = 2³ · 3² · 5, and any tree ends with the same primes."""

    def construct(self):
        mobs = []
        for k, (val, (x, y), parent) in enumerate(NODES):
            tex = MathTex(val, font_size=46 if k else 56).move_to([x, y, 0])
            is_leaf = all(p != k for _, _, p in NODES)
            if is_leaf:
                tex.set_color(PRIMES[val])
            group = VGroup(tex)
            if is_leaf:
                group.add(Circle(radius=0.36, color=PRIMES[val], stroke_width=3).move_to(tex))
            anims = [FadeIn(group, shift=DOWN * 0.2)]
            if parent is not None:
                p = mobs[parent][0]
                anims.append(Create(Line(p.get_bottom() + DOWN * 0.08, tex.get_top() + UP * 0.08, color=MUTED, stroke_width=3)))
            mobs.append(group)
            if parent is None:
                self.play(*anims)
            elif k in (1, 3, 7):
                pending = anims
            else:
                self.play(*pending, *anims, run_time=0.8)
                pending = []
            if k in (2, 6, 10):
                self.wait(0.3)

        leaves = [mobs[k] for k in (7, 8, 9, 10, 5, 6)]
        row = MathTex("360", "=", "2", r"\cdot", "3", r"\cdot", "2", r"\cdot", "3", r"\cdot", "2", r"\cdot", "5", font_size=BODY_SIZE + 4)
        row.move_to([-2.6, -2.6, 0])
        for i, v in zip((2, 4, 6, 8, 10, 12), ("2", "3", "2", "3", "2", "5")):
            row[i].set_color(PRIMES[v])
        self.play(Write(row[:2]), *[TransformFromCopy(l[0], row[i]) for l, i in zip(leaves, (2, 4, 6, 8, 10, 12))],
                  FadeIn(row[3::2]), run_time=1.6)
        power = MathTex("360", "=", "2^3", r"\cdot", "3^2", r"\cdot", "5", font_size=TITLE_SIZE).move_to([-2.6, -3.4, 0])
        power[2].set_color(PRIMARY)
        power[4].set_color(SECONDARY)
        power[6].set_color(HIGHLIGHT)
        self.play(row.animate.shift(UP * 0.1).set_opacity(0.5), Write(power))

        # Another tree, the same primes
        alt = VGroup(MathTex(r"360 = 8 \cdot 45", font_size=38),
                     MathTex(r"= (2\cdot 2\cdot 2)\cdot(3\cdot 3\cdot 5)", font_size=38),
                     MathTex(r"= 2^3 \cdot 3^2 \cdot 5", color=ACCENT, font_size=42)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        alt.to_edge(RIGHT, buff=0.5).shift(UP * 1.0)
        for a in alt:
            self.play(Write(a), run_time=0.9)
        self.wait(2)
