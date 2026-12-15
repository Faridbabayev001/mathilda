import { getCollection, type CollectionEntry } from "astro:content";
import { areaForTag, type Area } from "./areas";
import { DEFAULT_LANG, splitId, type Lang } from "./i18n";

export interface TopicItem {
  slug: string;
  lang: Lang;
  entry: CollectionEntry<"topics">;
  /** The category always comes from the first tag of the main (Azerbaijani) file. */
  area: Area;
  /** Languages this topic is available in */
  langs: Lang[];
}

/** Non-draft topics in the given language, sorted by `order`, then by title. */
export async function getTopics(lang: Lang): Promise<TopicItem[]> {
  const all = await getCollection("topics", ({ data }) => !data.draft);
  const base = new Map<string, CollectionEntry<"topics">>();
  const langsBySlug = new Map<string, Lang[]>();
  for (const e of all) {
    const { lang: l, slug } = splitId(e.id);
    if (l === DEFAULT_LANG) base.set(slug, e);
    langsBySlug.set(slug, [...(langsBySlug.get(slug) ?? []), l]);
  }
  return all
    .map((entry) => ({ entry, ...splitId(entry.id) }))
    .filter((x) => x.lang === lang && base.has(x.slug))
    .map(({ entry, slug }) => ({
      slug,
      lang,
      entry,
      area: areaForTag(base.get(slug)!.data.tags[0]),
      langs: langsBySlug.get(slug)!,
    }))
    .sort(
      (a, b) =>
        a.entry.data.order - b.entry.data.order || a.entry.data.title.localeCompare(b.entry.data.title, lang),
    );
}
