#!/usr/bin/env python3
"""Finds `::manim{scene="..."}` directives in the Markdown files (index.md and translations
such as index.en.md) and renders the scenes they reference.

Usage:
    uv run python scripts/render.py                       # everything, low quality
    uv run python scripts/render.py --topic <slug> --quality h
    uv run python scripts/render.py --check               # validate only
    uv run python scripts/render.py --force               # ignore the hash cache
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOPICS_DIR = ROOT / "content" / "topics"
SHARED_DIR = ROOT / "shared"
VIDEOS_DIR = ROOT / "site" / "public" / "videos"
MANIFEST_PATH = VIDEOS_DIR / "manifest.json"
TMP_DIR = ROOT / ".manim_tmp"

QUALITIES = ("l", "m", "h", "k")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
# A leaf directive on its own line: ::manim{...}
DIRECTIVE_RE = re.compile(r"^[ \t]*::manim(?:\{(?P<attrs>[^}\n]*)\})?[ \t]*$", re.MULTILINE)
SCENE_ATTR_RE = re.compile(r"""\bscene\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'}]+))""")
SCENE_NAME_RE = re.compile(r"^[A-Z][A-Za-z0-9]*$")
LANG_FILE_RE = re.compile(r"^index\.([a-z]{2})\.md$")  # translation: index.en.md

# Terminal output symbols
OK, RUN, ERR, WARN = "✓", "▶", "✗", "!"


@dataclass
class Topic:
    slug: str
    dir: Path
    scenes: list[str] = field(default_factory=list)
    draft: bool = False

    @property
    def index_md(self) -> Path:
        return self.dir / "index.md"

    @property
    def scenes_py(self) -> Path:
        return self.dir / "scenes.py"


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    rendered: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)

    def error(self, msg: str) -> None:
        self.errors.append(msg)
        print(f"  {ERR} səhv: {msg}")

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)
        print(f"  {WARN} xəbərdarlıq: {msg}")


# --------------------------------------------------------------------------
# Parse
# --------------------------------------------------------------------------
def parse_frontmatter(text: str) -> dict[str, str]:
    """Minimal frontmatter parser: reads top-level `key: value` pairs only."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return data
        m = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*?)\s*$", line)
        if m:
            data[m.group(1)] = m.group(2)
    return {}  # unterminated frontmatter


def strip_code_blocks(text: str) -> str:
    """Strips ``` and ~~~ code blocks so that example directives are not treated as scenes."""
    return re.sub(r"^(```|~~~).*?^\1[ \t]*$", "", text, flags=re.MULTILINE | re.DOTALL)


def extract_scenes(text: str, topic: Topic, report: Report, fname: str = "index.md") -> list[str]:
    scenes: list[str] = []
    for m in DIRECTIVE_RE.finditer(strip_code_blocks(text)):
        attrs = m.group("attrs") or ""
        am = SCENE_ATTR_RE.search(attrs)
        name = next((g for g in am.groups() if g), "") if am else ""
        if not name:
            report.error(f"{topic.slug}/{fname}: `scene` atributu olmayan direktiv: {m.group(0).strip()}")
            continue
        if not SCENE_NAME_RE.match(name):
            report.error(f"{topic.slug}/{fname}: səhnə adı PascalCase olmalıdır: {name!r}")
            continue
        if name in scenes:
            report.warn(f"{topic.slug}: `{name}` səhnəsi {fname}-də bir neçə dəfə işlədilib")
            continue
        scenes.append(name)
    return scenes


def scene_classes(scenes_py: Path) -> set[str]:
    """Uses the AST to find classes derived from Scene (or from any base class named *Scene)."""
    tree = ast.parse(scenes_py.read_text(encoding="utf-8"), filename=str(scenes_py))
    bases: dict[str, list[str]] = {}
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            names = []
            for b in node.bases:
                if isinstance(b, ast.Name):
                    names.append(b.id)
                elif isinstance(b, ast.Attribute):  # e.g. manim.Scene
                    names.append(b.attr)
            bases[node.name] = names

    def is_scene(name: str, seen: frozenset[str] = frozenset()) -> bool:
        if name in seen:
            return False
        for base in bases.get(name, []):
            if base.endswith("Scene") and base not in bases:
                return True  # Scene, ThreeDScene, MovingCameraScene ...
            if base in bases and is_scene(base, seen | {name}):
                return True
        return False

    return {name for name in bases if is_scene(name)}


def load_topics(only: str | None, report: Report) -> list[Topic]:
    """Reads the topic folders. index.md is the main (Azerbaijani) file and is required;
    index.<lang>.md (e.g. index.en.md) files are optional translations. Scenes are shared by all languages."""
    topics: list[Topic] = []
    dirs = sorted({p.parent for p in TOPICS_DIR.glob("*/index*.md")})
    for topic_dir in dirs:
        slug = topic_dir.name
        if only and slug != only:
            continue
        topic = Topic(slug=slug, dir=topic_dir)
        print(f"\n[{slug}]")
        if not SLUG_RE.match(slug):
            report.error(f"qovluq adı kebab-case olmalıdır: {slug!r}")
            continue
        if not topic.index_md.exists():
            report.error(f"{slug}: əsas fayl index.md yoxdur (tərcümə faylı yalnız onunla birlikdə ola bilər)")
            continue

        md_files = [topic.index_md]
        for f in sorted(topic_dir.glob("index.*.md")):
            if LANG_FILE_RE.match(f.name):
                md_files.append(f)
            else:
                report.error(f"{slug}: tanınmayan fayl adı {f.name!r} (gözlənilən: index.en.md kimi)")

        drafts = 0
        for md in md_files:
            text = md.read_text(encoding="utf-8")
            fm = parse_frontmatter(text)
            if not fm.get("title"):
                report.error(f"{slug}/{md.name}: frontmatter-də `title` yoxdur")
            if fm.get("draft", "").lower() == "true":
                drafts += 1
                print(f"  {OK} {md.name}: draft, ötürüldü")
                continue
            for scene in extract_scenes(text, topic, report, md.name):
                if scene not in topic.scenes:
                    topic.scenes.append(scene)

        topic.draft = drafts == len(md_files)
        if len(md_files) > 1:
            print(f"  {OK} dillər: {', '.join(lang_of(f) for f in md_files)}")
        if not topic.draft:
            validate_topic(topic, report)
        topics.append(topic)
    if only and not topics:
        report.error(f"mövzu tapılmadı: content/topics/{only}/index.md")
    return topics


def lang_of(md: Path) -> str:
    m = LANG_FILE_RE.match(md.name)
    return m.group(1) if m else "az"


def validate_topic(topic: Topic, report: Report) -> None:
    if not topic.scenes:
        print(f"  {OK} səhnə yoxdur")
        return
    if not topic.scenes_py.exists():
        report.error(f"{topic.slug}: scenes.py mövcud deyil ({rel(topic.scenes_py)})")
        topic.scenes = []
        return
    try:
        classes = scene_classes(topic.scenes_py)
    except SyntaxError as e:
        report.error(f"{topic.slug}: scenes.py-da sintaksis səhvi: {e}")
        topic.scenes = []
        return
    valid = []
    for name in topic.scenes:
        if name in classes:
            valid.append(name)
        else:
            report.error(f"{topic.slug}: `{name}` səhnə class-ı {rel(topic.scenes_py)}-da tapılmadı")
    topic.scenes = valid
    if valid:
        print(f"  {OK} səhnələr: {', '.join(valid)}")


# --------------------------------------------------------------------------
# Render
# --------------------------------------------------------------------------
def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def topic_hash(topic: Topic, quality: str) -> str:
    h = hashlib.sha256()
    h.update(f"quality={quality}\n".encode())
    files = [topic.scenes_py, *sorted(SHARED_DIR.glob("*.py"))]
    for f in files:
        h.update(rel(f).encode() + b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def load_manifest() -> dict[str, dict]:
    if MANIFEST_PATH.exists():
        try:
            return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"  {WARN} manifest.json oxuna bilmədi, yenisi yaradılır")
    return {}


def save_manifest(manifest: dict[str, dict]) -> None:
    VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(
        json.dumps(dict(sorted(manifest.items())), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def render_scene(topic: Topic, scene: str, quality: str) -> Path:
    """Renders a scene and returns the path of the resulting .mp4 file."""
    # Remove stale output with the same name so the wrong file is never picked up
    for old in TMP_DIR.glob(f"videos/**/{scene}.mp4"):
        old.unlink()
    cmd = [
        sys.executable, "-m", "manim",
        f"-q{quality}",
        "--media_dir", str(TMP_DIR),
        rel(topic.scenes_py),
        scene,
    ]
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if result.returncode != 0:
        tail = "\n".join((result.stdout + result.stderr).strip().splitlines()[-20:])
        raise RuntimeError(f"manim exit code {result.returncode}\n{tail}")
    outputs = sorted(TMP_DIR.glob(f"videos/**/{scene}.mp4"), key=lambda p: p.stat().st_mtime)
    if not outputs:
        raise RuntimeError(f"render nəticəsi tapılmadı: {rel(TMP_DIR)}/videos/**/{scene}.mp4")
    return outputs[-1]


def make_poster(video: Path) -> None:
    """Saves the last frame of the video as its poster/thumbnail: <Scene>.jpg (960px wide)."""
    poster = video.with_suffix(".jpg")
    cmd = ["ffmpeg", "-y", "-v", "error", "-sseof", "-0.2", "-i", str(video),
           "-frames:v", "1", "-vf", "scale='min(960,iw)':-2", "-q:v", "3", str(poster)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0 or not poster.exists():
        raise RuntimeError(f"poster çıxarılmadı: {result.stderr.strip()}")


def render_topics(topics: list[Topic], quality: str, force: bool, only: str | None,
                  report: Report, cleanup: bool = True) -> None:
    manifest = load_manifest()
    wanted: set[str] = set()

    print("\n--- Render ---")
    for topic in topics:
        if topic.draft or not topic.scenes:
            continue
        digest = topic_hash(topic, quality)
        for scene in topic.scenes:
            key = f"{topic.slug}/{scene}"
            wanted.add(key)
            target = VIDEOS_DIR / topic.slug / f"{scene}.mp4"
            entry = manifest.get(key, {})
            if not force and entry.get("hash") == digest and target.exists():
                print(f"  {OK} ötürüldü  {key} (dəyişməyib)")
                report.skipped.append(key)
                if not target.with_suffix(".jpg").exists():
                    try:
                        make_poster(target)
                    except RuntimeError as e:
                        report.error(f"{key}: {e}")
                continue
            print(f"  {RUN} render    {key} (-q{quality}) ...", flush=True)
            try:
                output = render_scene(topic, scene, quality)
            except RuntimeError as e:
                report.error(f"{key}: render alınmadı\n{e}")
                manifest.pop(key, None)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(output, target)
            try:
                make_poster(target)
            except RuntimeError as e:
                report.error(f"{key}: {e}")
            manifest[key] = {"hash": digest, "quality": quality}
            report.rendered.append(key)
            print(f"  {OK} hazırdır   {rel(target)}")

    # Remove stale videos (only within the topics being processed).
    # Skip this when validation failed, so a mistyped scene name never deletes a video.
    if not cleanup:
        print(f"  {WARN} validasiya səhvlərinə görə köhnə videolar təmizlənmədi")
        save_manifest(manifest)
        return
    in_scope = {t.slug for t in topics} if only else None
    on_disk = {
        f"{p.parent.name}/{p.stem}" for p in VIDEOS_DIR.glob("*/*.mp4")
    } if VIDEOS_DIR.exists() else set()
    for key in sorted((set(manifest) | on_disk) - wanted):
        slug = key.split("/", 1)[0]
        if in_scope is not None and slug not in in_scope:
            continue
        manifest.pop(key, None)
        video = VIDEOS_DIR / f"{key}.mp4"
        for f in (video, video.with_suffix(".jpg")):
            if f.exists():
                f.unlink()
        if video.parent.exists() and not any(video.parent.iterdir()):
            video.parent.rmdir()
        report.removed.append(key)
        print(f"  {OK} silindi    {key} (artıq md-də yoxdur)")

    save_manifest(manifest)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manim səhnələrini md fayllarına görə render edir.")
    parser.add_argument("--quality", "-q", choices=QUALITIES, default="l",
                        help="manim keyfiyyəti: l=480p15, m=720p30, h=1080p60, k=2160p60 (default: l)")
    parser.add_argument("--topic", help="yalnız bu slug-ı işlə")
    parser.add_argument("--force", action="store_true", help="hash-a baxmadan yenidən render et")
    parser.add_argument("--check", action="store_true", help="render etmə, yalnız validasiya et")
    args = parser.parse_args(argv)

    report = Report()
    print("--- Validasiya ---")
    topics = load_topics(args.topic, report)

    if not args.check:
        try:
            render_topics(topics, args.quality, args.force, args.topic, report,
                          cleanup=not report.errors)
        finally:
            shutil.rmtree(TMP_DIR, ignore_errors=True)

    print("\n--- Xülasə ---")
    print(f"  mövzular: {len(topics)}  səhnələr: {sum(len(t.scenes) for t in topics)}")
    if not args.check:
        print(f"  {RUN} render: {len(report.rendered)}  {OK} ötürüldü: {len(report.skipped)}  "
              f"silindi: {len(report.removed)}")
    print(f"  {WARN} xəbərdarlıq: {len(report.warnings)}  {ERR} səhv: {len(report.errors)}")
    if report.errors:
        print("\nSəhvlər:")
        for e in report.errors:
            print(f"  {ERR} {e}")
        return 1
    print(f"\n{OK} Hazırdır.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
