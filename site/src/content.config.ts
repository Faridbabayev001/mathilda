import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";

const topics = defineCollection({
  loader: glob({
    // index.md (Azerbaijani, main) and optional translations: index.en.md ...
    pattern: "*/index*.md",
    base: "../content/topics",
    // "pythagorean-theorem/index.md"    -> "az/pythagorean-theorem"
    // "pythagorean-theorem/index.en.md" -> "en/pythagorean-theorem"
    generateId: ({ entry }) => {
      const [slug, file] = entry.split("/");
      const lang = file.match(/^index\.([a-z]{2})\.md$/)?.[1] ?? "az";
      return `${lang}/${slug}`;
    },
  }),
  schema: z.object({
    title: z.string(),
    description: z.string().optional(),
    tags: z.array(z.string()).default([]),
    order: z.number().default(0),
    draft: z.boolean().default(false),
  }),
});

export const collections = { topics };
