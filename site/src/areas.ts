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
  { id: "arithmetic", tag: "hesab", name: { az: "Hesab", en: "Arithmetic", ru: "Арифметика", tr: "Aritmetik" } },
  { id: "algebra", tag: "cəbr", name: { az: "Cəbr", en: "Algebra", ru: "Алгебра", tr: "Cebir" } },
  { id: "geometry", tag: "həndəsə", name: { az: "Həndəsə", en: "Geometry", ru: "Геометрия", tr: "Geometri" } },
  { id: "trigonometry", tag: "triqonometriya", name: { az: "Triqonometriya", en: "Trigonometry", ru: "Тригонометрия", tr: "Trigonometri" } },
  { id: "calculus", tag: "analiz", name: { az: "Riyazi analiz", en: "Calculus", ru: "Математический анализ", tr: "Analiz" } },
  { id: "linear-algebra", tag: "xətti cəbr", name: { az: "Xətti cəbr", en: "Linear algebra", ru: "Линейная алгебра", tr: "Lineer cebir" } },
  { id: "probability", tag: "ehtimal", name: { az: "Ehtimal və statistika", en: "Probability and statistics", ru: "Теория вероятностей и статистика", tr: "Olasılık ve istatistik" } },
  { id: "number-theory", tag: "ədədlər nəzəriyyəsi", name: { az: "Ədədlər nəzəriyyəsi", en: "Number theory", ru: "Теория чисел", tr: "Sayılar teorisi" } },
  { id: "discrete", tag: "diskret riyaziyyat", name: { az: "Diskret riyaziyyat", en: "Discrete mathematics", ru: "Дискретная математика", tr: "Ayrık matematik" } },
  { id: "complex", tag: "kompleks ədədlər", name: { az: "Kompleks ədədlər", en: "Complex numbers", ru: "Комплексные числа", tr: "Karmaşık sayılar" } },
  { id: "differential-equations", tag: "diferensial tənliklər", name: { az: "Diferensial tənliklər", en: "Differential equations", ru: "Дифференциальные уравнения", tr: "Diferansiyel denklemler" } },
];

const byTag = new Map(AREAS.map((a) => [a.tag.toLocaleLowerCase("az"), a]));

/** Returns the category for a tag; creates one for unknown tags. */
export function areaForTag(tag: string | undefined): Area {
  if (!tag) return { id: "other", tag: "", name: { az: "Digər", en: "Other", ru: "Другое", tr: "Diğer" } };
  const known = byTag.get(tag.toLocaleLowerCase("az"));
  if (known) return known;
  const id = "t-" + encodeURIComponent(tag.toLocaleLowerCase("az").replace(/\s+/g, "-"));
  const name = tag.charAt(0).toLocaleUpperCase("az") + tag.slice(1);
  return { id, tag, name: { az: name, en: name, ru: name, tr: name } };
}
