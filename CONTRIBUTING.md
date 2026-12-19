# Contributing

Thank you! This document explains how to add a topic or a translation.
First complete the setup steps in the [README](README.md).

## Adding a topic

Looking for something to write? Pick a ⬜ topic from [ROADMAP.md](ROADMAP.md) and mark it 🟨 in your PR.

1. **Create a folder:** `content/topics/<slug>/`. The slug is kebab-case and in English,
   e.g. `pythagorean-theorem`, `derivative-intuition`.

2. **Write `index.md`** (in Azerbaijani, the site's main language):

   ```md
   ---
   title: "Pifaqor teoremi"               # required; keep it in quotes
   description: "Qısa bir cümlə"          # quoted, so a ":" inside cannot break YAML
   tags: [həndəsə]
   order: 1                               # position on the home page (default 0)
   draft: false                           # if true, the site and the renderer skip it
   ---

   Mətn Azərbaycan dilindədir. Formullar: $a^2 + b^2 = c^2$ və ya ayrıca sətirdə:

   $$a^2 + b^2 = c^2$$

   ::manim{scene="SquaresOnSides"}
   ```

   - **The first tag is the topic's category** (the section it appears in on the home page).
     Existing categories are listed in `site/src/areas.ts` (`həndəsə`, `analiz`, `cəbr`, `ehtimal`, ...).
     If you need a new category, add one line to that file.
   - A video block must stand **on its own line**: `::manim{scene="SceneName"}`.
   - Do not use the same scene twice in one md file.

3. **Write `scenes.py`** (in the same folder):

   ```python
   from manim import *
   from shared.style import *


   class SquaresOnSides(Scene):
       def construct(self):
           formula = colored_tex("a^2", "+", "b^2", "=", "c^2",
                                 colors={0: SECONDARY, 2: ACCENT, 4: HIGHLIGHT})
           self.play(Write(formula))
           ...
   ```

   - Use Manim Community only (`from manim import *`), **not** ManimGL (`manimlib`).
   - Take colours and helpers from `shared/style.py`: `PRIMARY`, `SECONDARY`, `ACCENT`,
     `HIGHLIGHT`, `MUTED`, `TEXT_COLOR`, `label()`, `colored_tex()`.
   - **Videos contain no words.** Only numbers, formulas (`MathTex`) and graphics appear on screen;
     the explanation in words goes into the md file. That way one video works in every language.
     Do not write words with `Text(...)` or `\text{...}`.
   - Keep each scene around 10-30 seconds.

4. **Preview and render:**

   ```bash
   uv run manim -pql content/topics/<slug>/scenes.py <SceneName>   # quick preview
   uv run python scripts/render.py --topic <slug>                  # video for the site
   cd site && npm run dev                                          # check the page
   ```

## Translating (optional)

The site is in Azerbaijani (`/`), English (`/en/`), Russian (`/ru/`) and Turkish (`/tr/`). Azerbaijani is the main language:
every topic needs an `index.md`. To translate a topic, add `index.en.md`, `index.ru.md` or `index.tr.md` to the same folder:

```
content/topics/pythagorean-theorem/
├── index.md       # Azerbaijani (required)
├── index.en.md    # English (optional)
├── index.ru.md    # Russian (optional)
├── index.tr.md    # Turkish (optional)
└── scenes.py      # videos are shared
```

- The frontmatter is the same: translate `title` and `description`; keep `order` as in the main file.
  The category always comes from the first tag of `index.md`.
- Keep the `::manim{scene="..."}` lines as they are; no new videos need to be rendered.
- An untranslated topic does not appear in that language's catalogue; a link to the Azerbaijani version is shown there instead.
  On a topic page, the language switch goes to the same topic if it is translated, otherwise to that language's home page.
- Interface strings (`Mövzu axtar`, `Hamısı`, ...) live in `site/src/i18n.ts`, category names in `site/src/areas.ts`.

### Adding a new language

1. Add its code to `LANGS` in `site/src/i18n.ts` and a dictionary for it in `UI`.
2. Add its category names to every entry in `site/src/areas.ts` (TypeScript reports any that are missing).
3. Add its in-page messages to `MESSAGES` in `site/src/plugins/remark-manim.mjs`.

The `site/src/pages/[lang]/` routes and `render.py` pick the language up automatically.

## Naming rules

| What | Format | Example |
|---|---|---|
| Topic folder (slug) | kebab-case, English | `derivative-intuition` |
| Scene class | PascalCase, English | `SecantToTangent` |
| Code, variables, file names, comments | English | `grid_lines`, `scenes.py` |
| Content (md text) | Azerbaijani in `index.md`, translations in `index.en.md`, `index.ru.md`, `index.tr.md` | `Yerdəyişmə ilə isbat` |

A scene class must derive from `Scene` or one of its variants (`ThreeDScene`, `MovingCameraScene`, ...).

## Before opening a PR

```bash
uv run python scripts/render.py --check
```

This does not render; it only checks that `scenes.py` exists, that every scene class referenced in the md
files exists, and that each directive has a `scene` attribute. It exits with code 1 on errors. CI runs the
same check on every PR, then renders the changed topics at low quality and builds the site.

## Do not commit

Videos are rendered in CI. **Never** add these to git:

- `site/public/videos/` (rendered videos, posters and `manifest.json`)
- `media/` (output of `manim -p`)
- `.manim_tmp/`

All of them are already in `.gitignore`.

When your topic is published, mark it ✅ in [ROADMAP.md](ROADMAP.md).
