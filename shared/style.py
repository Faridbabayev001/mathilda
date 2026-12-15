"""Shared colour palette, sizes and small helpers.

Videos contain no words: only numbers, formulas (MathTex) and graphics are shown on screen.
The explanation in words lives in the md files, so the same video works in every language.

Usage:
    from manim import *
    from shared.style import *
"""

from manim import MathTex, config

__all__ = [
    "BG_COLOR",
    "PRIMARY",
    "SECONDARY",
    "ACCENT",
    "HIGHLIGHT",
    "MUTED",
    "TEXT_COLOR",
    "TITLE_SIZE",
    "BODY_SIZE",
    "LABEL_SIZE",
    "label",
    "colored_tex",
]

# --- Palette ---------------------------------------------------------------
BG_COLOR = "#1E1E2E"
PRIMARY = "#89B4FA"     # blue
SECONDARY = "#A6E3A1"   # green
ACCENT = "#F9E2AF"      # yellow
HIGHLIGHT = "#F38BA8"   # pink/red
MUTED = "#6C7086"       # grey
TEXT_COLOR = "#CDD6F4"

# --- Sizes -----------------------------------------------------------------
TITLE_SIZE = 60
BODY_SIZE = 40
LABEL_SIZE = 32

config.background_color = BG_COLOR


# --- Helpers ---------------------------------------------------------------
def label(tex: str, color: str = TEXT_COLOR, size: float = LABEL_SIZE) -> MathTex:
    """A formula label, e.g. label("a^2", SECONDARY)."""
    return MathTex(tex, color=color, font_size=size)


def colored_tex(*parts: str, colors: dict[int, str], size: float = BODY_SIZE) -> MathTex:
    """A formula with separately coloured parts: colored_tex("a^2", "+", "b^2", colors={0: SECONDARY, 2: ACCENT})."""
    tex = MathTex(*parts, font_size=size, color=TEXT_COLOR)
    for i, c in colors.items():
        tex[i].set_color(c)
    return tex
