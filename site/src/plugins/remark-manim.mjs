// Turns `::manim{scene="SceneName"}` leaf directives into <figure class="manim"><video> elements.
import { existsSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { visit } from "unist-util-visit";

const SITE_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const VIDEOS_DIR = path.join(SITE_DIR, "public", "videos");

/** Text shown inside the page, per content language (index.md = az, index.<lang>.md). */
const MESSAGES = {
  az: { animation: "Animasiya", noVideo: "Brauzeriniz video elementini dəstəkləmir.", notRendered: "Video hələ render olunmayıb: " },
  en: { animation: "Animation", noVideo: "Your browser does not support video.", notRendered: "Video not rendered yet: " },
  ru: { animation: "Анимация", noVideo: "Ваш браузер не поддерживает видео.", notRendered: "Видео ещё не отрендерено: " },
  tr: { animation: "Animasyon", noVideo: "Tarayıcınız video öğesini desteklemiyor.", notRendered: "Video henüz oluşturulmadı: " },
};

/** Gets the topic slug from the Markdown file path: .../content/topics/<slug>/index.md */
function slugFromFile(file) {
  const candidates = [file.path, ...(file.history ?? [])].filter(Boolean);
  for (const p of candidates) {
    const parts = String(p).split(/[\\/]/);
    const i = parts.lastIndexOf("topics");
    if (i !== -1 && parts[i + 1] && /^index(\.[a-z]{2})?\.md$/.test(parts[i + 2] ?? "")) return parts[i + 1];
  }
  return null;
}

function joinUrl(base, ...rest) {
  const b = base.endsWith("/") ? base : `${base}/`;
  return b + rest.map(encodeURIComponent).join("/");
}

/** @param {{ base?: string, videosDir?: string }} [options] */
export default function remarkManim(options = {}) {
  const base = options.base ?? "/";
  const videosDir = options.videosDir ?? VIDEOS_DIR;

  return (tree, file) => {
    visit(tree, (node) => {
      if (node.type !== "leafDirective" || node.name !== "manim") return;

      const scene = node.attributes?.scene?.trim();
      if (!scene) {
        file.fail(
          '`::manim` direktivində `scene` atributu yoxdur. Düzgün yazılış: ::manim{scene="SceneName"}',
          node,
          "remark-manim:missing-scene",
        );
      }

      const slug = slugFromFile(file);
      if (!slug) {
        file.fail(
          `remark-manim: mövzu slug-ı fayl yolundan tapılmadı (path=${file.path ?? "?"}). ` +
            "Fayl content/topics/<slug>/index.md yolunda olmalıdır.",
          node,
        );
      }

      const videoPath = path.join(videosDir, slug, `${scene}.mp4`);
      const msg = MESSAGES[String(file.path ?? "").match(/index\.([a-z]{2})\.md$/)?.[1]] ?? MESSAGES.az;
      node.data ??= {};

      if (existsSync(videoPath)) {
        node.data.hName = "figure";
        node.data.hProperties = { className: ["manim"], dataScene: scene };
        node.data.hChildren = [
          {
            type: "element",
            tagName: "video",
            properties: {
              controls: true,
              loop: true,
              muted: true,
              playsInline: true,
              preload: "metadata",
              ...(existsSync(videoPath.replace(/\.mp4$/, ".jpg"))
                ? { poster: joinUrl(base, "videos", slug, `${scene}.jpg`) }
                : {}),
              ariaLabel: `${msg.animation}: ${scene}`,
            },
            children: [
              {
                type: "element",
                tagName: "source",
                properties: { src: joinUrl(base, "videos", slug, `${scene}.mp4`), type: "video/mp4" },
                children: [],
              },
              { type: "text", value: msg.noVideo },
            ],
          },
        ];
      } else {
        file.message(`Video tapılmadı: ${path.relative(SITE_DIR, videoPath)}`, node, "remark-manim:missing-video");
        node.data.hName = "div";
        node.data.hProperties = { className: ["manim-missing"], role: "note", dataScene: scene };
        node.data.hChildren = [
          { type: "element", tagName: "strong", properties: {}, children: [{ type: "text", value: msg.notRendered }] },
          {
            type: "element",
            tagName: "code",
            properties: {},
            children: [{ type: "text", value: `uv run python scripts/render.py --topic ${slug}` }],
          },
        ];
      }
    });
  };
}
