// Math categories. A topic's category is the FIRST tag in its index.md (`tags: [həndəsə, ...]`).
// To add a category, add one line here; the order here is the order on the home page.
// Tags missing from this list still work: they appear at the end as a category of their own.
import type { Lang } from "./i18n";

export interface Area {
  /** ASCII id used as the URL anchor: /#geometry */
  id: string;
  /** The tag as written in index.md */
  tag: string;
  name: Record<Lang, string>;
}

export const AREAS: Area[] = [
  { id: "arithmetic", tag: "hesab", name: { az: "Hesab", en: "Arithmetic", ru: "Арифметика" } },
  { id: "algebra", tag: "cəbr", name: { az: "Cəbr", en: "Algebra", ru: "Алгебра" } },
  { id: "geometry", tag: "həndəsə", name: { az: "Həndəsə", en: "Geometry", ru: "Геометрия" } },
  { id: "trigonometry", tag: "triqonometriya", name: { az: "Triqonometriya", en: "Trigonometry", ru: "Тригонометрия" } },
  { id: "calculus", tag: "analiz", name: { az: "Riyazi analiz", en: "Calculus", ru: "Математический анализ" } },
  { id: "linear-algebra", tag: "xətti cəbr", name: { az: "Xətti cəbr", en: "Linear algebra", ru: "Линейная алгебра" } },
  { id: "probability", tag: "ehtimal", name: { az: "Ehtimal və statistika", en: "Probability and statistics", ru: "Теория вероятностей и статистика" } },
  { id: "number-theory", tag: "ədədlər nəzəriyyəsi", name: { az: "Ədədlər nəzəriyyəsi", en: "Number theory", ru: "Теория чисел" } },
  { id: "discrete", tag: "diskret riyaziyyat", name: { az: "Diskret riyaziyyat", en: "Discrete mathematics", ru: "Дискретная математика" } },
  { id: "complex", tag: "kompleks ədədlər", name: { az: "Kompleks ədədlər", en: "Complex numbers", ru: "Комплексные числа" } },
  { id: "differential-equations", tag: "diferensial tənliklər", name: { az: "Diferensial tənliklər", en: "Differential equations", ru: "Дифференциальные уравнения" } },
];

const byTag = new Map(AREAS.map((a) => [a.tag.toLocaleLowerCase("az"), a]));

/** Returns the category for a tag; creates one for unknown tags. */
export function areaForTag(tag: string | undefined): Area {
  if (!tag) return { id: "other", tag: "", name: { az: "Digər", en: "Other", ru: "Другое" } };
  const known = byTag.get(tag.toLocaleLowerCase("az"));
  if (known) return known;
  const id = "t-" + encodeURIComponent(tag.toLocaleLowerCase("az").replace(/\s+/g, "-"));
  const name = tag.charAt(0).toLocaleUpperCase("az") + tag.slice(1);
  return { id, tag, name: { az: name, en: name, ru: name } };
}
