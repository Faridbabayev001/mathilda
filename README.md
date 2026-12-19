<p align="center">
  <img src="site/public/logo.svg" alt="Mathilda logo" width="96">
</p>

# Mathilda

The logo is the summation sign **Σ** turned 90° clockwise, which becomes an **M**.

Mathilda is an open-source project that explains math topics with short texts, formulas and animations.

- Each topic is written in Markdown: `content/topics/<slug>/index.md` (Azerbaijani), with optional
  translations in `index.en.md`, `index.ru.md` and `index.tr.md`. The site serves Azerbaijani at `/`, English at
  `/en/`, Russian at `/ru/` and Turkish at `/tr/`.
- Animations are written in Python with [Manim Community Edition](https://www.manim.community/) (`scenes.py`).
  Videos contain no words (only numbers, formulas and graphics), so the same video serves every language.
- `scripts/render.py` finds the `::manim{scene="..."}` blocks in the md files and renders the videos.
- A static site built with [Astro](https://astro.build/) shows formulas with KaTeX and animations as videos.
- GitHub Actions renders the videos and deploys the site to GitHub Pages.

**Demo:** https://faridbabayev001.github.io/mathilda/

## Setup

You need [uv](https://docs.astral.sh/uv/getting-started/installation/), Node.js 22+,
ffmpeg, LaTeX (for MathTex), Cairo and Pango. uv can install Python 3.12+ by itself.

### Linux (Debian/Ubuntu)

```bash
sudo apt install ffmpeg libcairo2-dev libpango1.0-dev pkg-config \
  texlive texlive-latex-extra texlive-fonts-extra dvisvgm
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### macOS

```bash
brew install uv ffmpeg cairo pango pkg-config node
brew install --cask mactex-no-gui   # or the smaller basictex
```

### Windows

```powershell
winget install astral-sh.uv Gyan.FFmpeg OpenJS.NodeJS.LTS MiKTeX.MiKTeX
```

On Windows, Cairo and Pango ship inside Manim's wheels. MiKTeX downloads missing LaTeX packages
on first use. More details:
[Manim installation docs](https://docs.manim.community/en/stable/installation.html).

### The project

```bash
git clone https://github.com/Faridbabayev001/mathilda.git
cd mathilda
uv sync
uv run manim checkhealth
uv run python scripts/render.py
cd site && npm install && npm run dev   # http://localhost:4321
```

## Commands

| Command | What it does |
|---|---|
| `uv sync` | Sets up the Python environment |
| `uv run manim checkhealth` | Checks the Manim installation |
| `uv run manim -pql content/topics/<slug>/scenes.py <Scene>` | Quick preview of one scene |
| `uv run python scripts/render.py` | Renders all scenes at low quality |
| `uv run python scripts/render.py --topic <slug> --quality h` | Renders one topic at high quality |
| `uv run python scripts/render.py --force` | Re-renders regardless of the hash |
| `uv run python scripts/render.py --check` | Validates only (no rendering) |
| `cd site && npm install && npm run dev` | Dev server: http://localhost:4321 |
| `cd site && npm run build && npm run preview` | Checks the production build |

For each scene, `render.py` computes a hash of `scenes.py` + `shared/*.py` + the quality and stores it in
`site/public/videos/manifest.json`. Unchanged scenes are not rendered again, and videos of scenes removed
from the md files are deleted automatically.

## Structure

```
content/topics/<slug>/   index.md (+ index.en.md, index.ru.md, index.tr.md) + scenes.py (one folder per topic)
shared/                  shared colours and helpers (from shared.style import *)
scripts/render.py        md -> video pipeline
site/                    Astro site
.github/workflows/       deploy.yml (main), pr-check.yml (PRs)
```

## Contributing

To add a topic or a translation, see [CONTRIBUTING.md](CONTRIBUTING.md).
The list of topics still to write is in [ROADMAP.md](ROADMAP.md).

## License

- Code (`scripts/`, `shared/`, `site/`, `scenes.py` files): [MIT](LICENSE).
- Content (the text in `index*.md` files and the rendered videos):
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
