// @ts-check
import { createHash } from "node:crypto";
import sitemap from "@astrojs/sitemap";
import { existsSync, readdirSync, statSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { unified } from "@astrojs/markdown-remark";
import { defineConfig } from "astro/config";
import rehypeKatex from "rehype-katex";
import remarkDirective from "remark-directive";
import remarkMath from "remark-math";
import remarkDisplayMath from "./src/plugins/remark-display-math.mjs";
import remarkManim from "./src/plugins/remark-manim.mjs";

// Locally: base "/". In CI: BASE_PATH="/<repo-name>", SITE_URL="https://<user>.github.io".
const site = process.env.SITE_URL || "http://localhost:4321";
const base = process.env.BASE_PATH || "/";

const videosDir = fileURLToPath(new URL("./public/videos/", import.meta.url));
const manifestPath = fileURLToPath(new URL("./public/videos/manifest.json", import.meta.url));

/**
 * Fingerprint of the rendered videos. The Astro Content Layer caches rendered Markdown and only
 * clears that cache when the config changes. Because this value is passed to the plugin options,
 * adding or removing a video changes the config and the `::manim` blocks are rendered again.
 */
function videosFingerprint() {
  const hash = createHash("sha256");
  if (!existsSync(videosDir)) return "none";
  for (const slug of readdirSync(videosDir).sort()) {
    const dir = videosDir + slug;
    if (!statSync(dir).isDirectory()) continue;
    for (const file of readdirSync(dir).sort()) {
      if (file.endsWith(".mp4") || file.endsWith(".jpg")) hash.update(`${slug}/${file}\n`);
    }
  }
  return hash.digest("hex").slice(0, 16);
}

/** In dev mode, restarts the server when manifest.json changes (i.e. after render.py runs). */
const watchVideos = {
  name: "manim-videos-watch",
  hooks: {
    /** @param {{ addWatchFile: (path: string) => void }} options */
    "astro:config:setup": ({ addWatchFile }) => addWatchFile(manifestPath),
  },
};

export default defineConfig({
  site,
  base,
  trailingSlash: "ignore",
  integrations: [
    // sitemap-index.xml with hreflang links between the language versions of each page
    sitemap({ i18n: { defaultLocale: "az", locales: { az: "az", en: "en", ru: "ru", tr: "tr" } } }),
    watchVideos,
  ],
  markdown: {
    // Astro 7: remark/rehype plugins are passed to the unified processor directly.
    processor: unified({
      remarkPlugins: [
        remarkDirective,
        remarkMath,
        remarkDisplayMath,
        [remarkManim, { base, videosDir, fingerprint: videosFingerprint() }],
      ],
      rehypePlugins: [rehypeKatex],
    }),
  },
});
