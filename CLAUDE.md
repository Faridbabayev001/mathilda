# Mathilda: Project Guide

This file is the full specification of the project. Read all of it before starting work.
Work in stages and check the "Acceptance criteria" at the end of each stage.
Move on to the next stage only once the previous one works.

## 1. About the project

An open-source project that explains math topics with animated videos.

- Each topic's explanation is written in a **Markdown** file (`index.md`; optional translations `index.en.md`, `index.ru.md`, `index.tr.md`).
- The animations for that topic are written in Python with **Manim Community Edition** (`scenes.py`).
- A script reads the md files, finds the scenes they need and renders them as videos.
- A static site built with **Astro** parses the md files. It renders formulas with KaTeX and turns
  `::manim{scene="..."}` lines into `<video>` elements.
- GitHub Actions renders the videos and deploys the site to GitHub Pages.
- The site's default language is Azerbaijani (`/`); the additional languages are English (`/en/`),
  Russian (`/ru/`) and Turkish (`/tr/`). Translation is optional: if `index.<lang>.md` is missing, the topic is not listed in that
  language and its Azerbaijani version is linked instead.
  Code, file names, identifiers, code comments and project docs are in English.
- Videos contain **no words**: only numbers, formulas (MathTex) and graphics. The explanation in words lives
  in the md files, so one video serves every language (`site/public/videos/<slug>/<Scene>.mp4`).

## 2. Technologies

| Part | Tool |
|---|---|
| Animation | Manim Community Edition (`manim` package, NOT ManimGL) |
| Python environment | uv, Python 3.12+ (`pyproject.toml` + `uv.lock`, no `requirements.txt`) |
| Frontend | Astro (latest stable), Content Layer API (`glob` loader) |
| Markdown | remark-directive, remark-math, rehype-katex, unist-util-visit (via `@astrojs/markdown-remark`) |
| CI/CD | GitHub Actions + GitHub Pages |
| System dependencies | ffmpeg, LaTeX (for MathTex) |

## 3. Folder structure

```
mathilda/
├── CLAUDE.md
├── README.md                  # project overview + local setup
├── CONTRIBUTING.md            # how to add a topic or a translation
├── LICENSE                    # MIT (code); CC BY-SA 4.0 note for content in README
├── pyproject.toml
├── uv.lock
├── .gitignore
├── content/
│   └── topics/
│       └── <slug>/            # e.g. pythagorean-theorem
│           ├── index.md       # Azerbaijani (required)
│           ├── index.en.md    # English (optional)
│           ├── index.ru.md    # Russian (optional)
│           ├── index.tr.md    # Turkish (optional)
│           └── scenes.py
├── shared/                    # Python package: shared style and helpers
│   ├── __init__.py
│   └── style.py
├── scripts/
│   └── render.py
├── site/                      # Astro project
│   ├── package.json
│   ├── astro.config.mjs
│   ├── public/
│   │   └── videos/            # GITIGNORED: rendered videos, posters, manifest.json
│   └── src/
│       ├── content.config.ts
│       ├── i18n.ts            # languages and UI strings
│       ├── areas.ts           # categories (first tag of index.md)
│       ├── topics.ts · media.ts · site.ts
│       ├── plugins/remark-manim.mjs, remark-display-math.mjs
│       ├── layouts/BaseLayout.astro
│       ├── components/CatalogPage.astro, TopicPage.astro, TopicCard.astro
│       ├── styles/global.css
│       └── pages/
│           ├── index.astro, topics/[slug].astro                # Azerbaijani (no prefix)
│           └── [lang]/index.astro, [lang]/topics/[slug].astro  # every other language (en, ru, tr)
└── .github/
    └── workflows/
        ├── deploy.yml         # main branch: render (h) + build + deploy
        └── pr-check.yml       # PR: validate + render (l) + build, NO deploy
```

## 4. Content format

### 4.1 `content/topics/<slug>/index.md`

```md
---
title: Pifaqor teoremi
description: Düzbucaqlı üçbucağın tərəfləri arasındakı əlaqə
tags: [həndəsə]
order: 1
---

Düzbucaqlı üçbucaqda katetlərin kvadratları cəmi hipotenuzun kvadratına bərabərdir:

$$a^2 + b^2 = c^2$$

::manim{scene="SquaresOnSides"}
```

Rules:
- The slug is kebab-case and matches the folder name.
- Frontmatter: `title` (required), `description`, `tags`, `order` (default 0), `draft` (default false).
- The first tag is the topic's category (see `site/src/areas.ts`).
- A video block stands on its own line: `::manim{scene="PascalCaseName"}`.
- The scene name must exist in the same folder's `scenes.py` as `class <Name>(Scene)`
  (ThreeDScene, MovingCameraScene etc. are accepted too).
- A translation (`index.en.md`, `index.ru.md`, `index.tr.md`) has the same frontmatter fields and the same `::manim` lines;
  the category always comes from `index.md`.

### 4.2 `content/topics/<slug>/scenes.py`

```python
from manim import *
from shared.style import *   # shared colours / helpers

class SquaresOnSides(Scene):
    def construct(self):
        ...
```

## 5. Component specification

### 5.1 `pyproject.toml` and `shared/`

- The `manim` dependency is installed with uv.
- `shared/` is an installable package, so that `from shared.style import *` works after `uv sync`
  without PYTHONPATH (hatchling, `packages = ["shared"]`).
- `shared/style.py` holds the colour palette, background colour, default sizes and small
  formula helpers (`label()`, `colored_tex()`). `config.background_color` is set here.

### 5.2 `scripts/render.py`

CLI arguments (argparse):
- `--quality l|m|h|k` (default `l`): manim's `-q` flag.
- `--topic <slug>`: render a single topic.
- `--force`: re-render regardless of the hash.
- `--check`: do not render, only validate (for CI and pre-commit).

Behaviour:
1. Finds `content/topics/*/index.md` and translation files (`index.<lang>.md`); scenes are merged across
   languages. Reads the frontmatter (simple parser) and skips files with `draft: true`.
2. Extracts `::manim{scene="X"}` directives with a regex.
3. Validates, collecting every error and exiting with code 1 at the end:
   - `scenes.py` does not exist;
   - the scene class is not found in `scenes.py` (checked with the AST, not a regex);
   - a translation exists without `index.md`;
   - the same scene is used twice in one md file (warning).
4. The hash is computed over `scenes.py` and `shared/*.py`, including the quality.
   `site/public/videos/manifest.json` stores `"<slug>/<Scene>": {"hash":..., "quality":...}`.
   If the hash matches and the video exists, rendering is skipped.
5. Render: `manim -q<Q> --media_dir .manim_tmp <scenes.py> <Scene>` (cwd = repo root).
   Find the output with a glob and copy it to `site/public/videos/<slug>/<Scene>.mp4`; the last frame is
   saved as `<Scene>.jpg` (poster and thumbnail). `.manim_tmp` is deleted at the end.
6. Every step is reported clearly (`✓ skipped`, `▶ render`, `✗ error`), followed by a summary.
7. Removes old videos that are no longer referenced from the manifest and the disk.

### 5.3 Astro site (`site/`)

`content.config.ts`:
- `glob({ pattern: "*/index*.md", base: "../content/topics", generateId })`; ids are `<lang>/<slug>` (`az/...`, `en/...`, `ru/...`).
  UI strings live in `src/i18n.ts`, categories (first tag) in `src/areas.ts`.
- The Zod schema matches the frontmatter in section 4.1.

`plugins/remark-manim.mjs`:
- Finds `leafDirective` nodes with `name === "manim"`.
- Takes the topic slug from the md file path (`file.path`, also checking `file.history`);
  this is tested and works in the Astro Content Layer.
- If `site/public/videos/<slug>/<Scene>.mp4` exists, the node becomes a `<video controls loop muted playsinline
  preload="metadata">` inside `<figure class="manim">`, with the poster when available.
  The `src` URL respects the Astro `base`.
- If the video is missing (local dev), a notice box is shown:
  `Video hələ render olunmayıb: uv run python scripts/render.py --topic <slug>`. The build does not stop.
- If the `scene` attribute is missing, the build fails with a clear message.

`astro.config.mjs`:
- `site` and `base` come from environment variables (`SITE_URL`, `BASE_PATH`).
  Locally `base: "/"`, in CI `"/<repo-name>"`.
- Plugins (passed to `unified()` from `@astrojs/markdown-remark`): `remarkDirective`, `remarkMath`,
  `remarkDisplayMath`, `remarkManim`, `rehypeKatex`.
- A fingerprint of the rendered videos is passed to `remarkManim`, so the Content Layer cache is cleared
  when videos are added or removed.

Pages and design:
- Home page: title, a full-width search, category chips below it, and topic cards in a grid grouped by
  category. The "All" view shows the first 8 topics per category with a "See all" link; picking a category
  (kept in the URL hash) or searching shows every match. Search ignores Azerbaijani diacritics.
- Topic page: breadcrumb (topics › category), title, description, content, previous/next links and an
  "Edit on GitHub" link to the right language file. Videos autoplay muted when scrolled into view, pause when
  they leave, play one at a time, loop, and stay paused once the user pauses them; no autoplay with
  `prefers-reduced-motion`.
- `BaseLayout.astro`: KaTeX CSS, `lang` per page, simple header/footer, language switch AZ · EN · RU · TR
  (to the same topic when translated, otherwise to that language's home page), `hreflang` links, light/dark theme.
- Adding a language: `LANGS` + `UI` in `i18n.ts`, names in `areas.ts`, `MESSAGES` in `remark-manim.mjs`.
- SEO lives in `BaseLayout.astro`, so every page gets it automatically: canonical, `hreflang` for each existing
  translation plus `x-default`, Open Graph and Twitter tags (topic share image = the first video's poster,
  otherwise `public/og.png`), JSON-LD (`WebSite` + `ItemList` on catalogues; `LearningResource`, `BreadcrumbList`
  and one `VideoObject` per video on topic pages). `@astrojs/sitemap` writes `sitemap-index.xml`; `robots.txt` is
  generated by `src/pages/robots.txt.ts`.
- The design stays simple and readable, like a catalogue: content width ~72ch, full-width rounded videos.
  No UI framework (React etc.); plain Astro and CSS.

### 5.4 GitHub Actions

`deploy.yml` (`push` to main + `workflow_dispatch`):
1. checkout → `astral-sh/setup-uv` → apt: `ffmpeg libcairo2-dev libpango1.0-dev texlive
   texlive-latex-extra texlive-fonts-extra dvisvgm`
2. `actions/cache`: cache `site/public/videos`
   (key: hashes of `scenes.py` + `shared/`, with `restore-keys`)
3. `uv sync` → `uv run python scripts/render.py --quality h`
4. Node 22 → `npm ci` → `npm run build` (`BASE_PATH` from the repo name)
5. `upload-pages-artifact` → `deploy-pages`

`pr-check.yml` (pull_request):
- `render.py --check`, then `--quality l` renders for changed topics only, then `npm run build`. No deploy.

### 5.5 Content

The topic list lives in `ROADMAP.md` (grouped by category, no school grades). Every topic is written in all
four languages (`index.md`, `index.en.md`, `index.ru.md`, `index.tr.md`) with 1–2 wordless scenes of 10–20 seconds that use
`shared/style.py`. Mark a topic ✅ in `ROADMAP.md` once it is published. Decimals in videos use a comma (`0{,}37`).

### 5.6 Documentation

- `README.md`: purpose, a place for the demo link, local setup (Windows/macOS/Linux), command table.
- `CONTRIBUTING.md`: how to add a topic and a translation, naming rules,
  running `render.py --check` before a PR, never committing videos.
- `.gitignore`: `site/public/videos/`, `.manim_tmp/`, `media/`, `__pycache__/`, `.venv/`,
  `site/node_modules/`, `site/dist/`, `site/.astro/`.

## 6. Stages

**Stage 1: Python side**
- pyproject, `shared/`, `render.py` and one sample topic.
- Acceptance criteria: `uv run manim checkhealth` passes; `uv run python scripts/render.py`
  puts the video in the right place; a second run skips rendering; a wrong scene name
  makes `--check` exit with code 1.

**Stage 2: Astro site**
- Content collection, remark plugin, pages, layout and styles.
- Acceptance criteria: `npm run dev` works; formulas render with KaTeX; videos play;
  a placeholder appears when a video is missing; `npm run build` passes without errors.

**Stage 3: CI/CD**
- `deploy.yml`, `pr-check.yml`.
- Acceptance criteria: valid YAML; the steps match the local commands.

**Stage 4: Content and docs**
- Second sample topic, README, CONTRIBUTING, LICENSE.

## 7. Local commands (also listed in the README)

```bash
uv sync                                            # Python environment
uv run manim checkhealth                           # check the Manim installation
uv run manim -pql content/topics/<slug>/scenes.py <Scene>   # quick preview of one scene
uv run python scripts/render.py                    # render everything at low quality
uv run python scripts/render.py --topic <slug> --quality h
uv run python scripts/render.py --check            # validate only
cd site && npm install && npm run dev              # http://localhost:4321
cd site && npm run build && npm run preview        # check the production build
```

## 8. Rules

- **Never** add videos, `media/` or `.manim_tmp/` to git.
- Do not use the ManimGL (`manimlib`) API; only `from manim import *`.
- Before adding a dependency, make sure it is really needed.
- When unsure about something (e.g. a changed Astro or Manim API), check the official docs instead of guessing.
- After each stage, briefly write what you did and how you tested it.
