// Scenes of each topic and their rendered media files (read from the file system at build time).
// Videos contain no words, so every language uses the same files: /videos/<slug>/<Scene>.mp4
import { existsSync, statSync } from "node:fs";
import path from "node:path";
import { url } from "./site";

const VIDEOS_DIR = path.resolve(process.cwd(), "public", "videos");
const DIRECTIVE_RE = /^[ \t]*::manim\{[^}\n]*\bscene\s*=\s*["']?([A-Za-z0-9_]+)/gm;

export interface Clip {
  scene: string;
  video: string | null;
  poster: string | null;
  /** When the video file was rendered (ISO date), for structured data */
  uploaded: string | null;
}

export function clipsOf(slug: string, body: string | undefined): Clip[] {
  const clean = (body ?? "").replace(/^(```|~~~)[\s\S]*?^\1/gm, "");
  const scenes = [...new Set([...clean.matchAll(DIRECTIVE_RE)].map((m) => m[1]))];
  return scenes.map((scene) => {
    const file = (ext: string) =>
      existsSync(path.join(VIDEOS_DIR, slug, `${scene}.${ext}`)) ? url(`videos/${slug}/${scene}.${ext}`) : null;
    const mp4 = path.join(VIDEOS_DIR, slug, `${scene}.mp4`);
    const uploaded = existsSync(mp4) ? statSync(mp4).mtime.toISOString() : null;
    return { scene, video: file("mp4"), poster: file("jpg"), uploaded };
  });
}
