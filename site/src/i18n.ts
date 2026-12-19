// Languages and interface strings. The default language is Azerbaijani and has no URL prefix:
//   az: /topics/<slug>/   en: /en/topics/<slug>/   ru: /ru/topics/<slug>/   tr: /tr/topics/<slug>/
// To add a language: add it to LANGS, add a dictionary to UI and category names to areas.ts.
// The src/pages/[lang]/ routes pick it up automatically.
import { url } from "./site";

export const LANGS = ["az", "en", "ru", "tr"] as const;
export type Lang = (typeof LANGS)[number];
export const DEFAULT_LANG: Lang = "az";

/** Open Graph locale for each language */
export const OG_LOCALE: Record<Lang, string> = { az: "az_AZ", en: "en_US", ru: "ru_RU", tr: "tr_TR" };

export const UI = {
  az: {
    langName: "Azərbaycanca",
    siteDescription: "Riyaziyyat mövzularının animasiyalarla izahı",
    navTopics: "Mövzular",
    themeDark: "Qaranlıq",
    themeLight: "İşıqlı",
    themeLabel: "Temanı dəyiş",
    catalogTitle: "Riyaziyyat mövzuları",
    catalogIntro: "Azərbaycan dilində qısa izahlar, formullar və animasiyalar.",
    searchLabel: "Mövzu axtar",
    searchPlaceholder: "Mövzu axtar, məsələn: törəmə",
    all: "Hamısı",
    categories: "Kateqoriyalar",
    topicsCount: "mövzu",
    video: "video",
    seeAll: "Hamısına bax",
    nothingFound: "Heç nə tapılmadı. Bu mövzunu siz əlavə edə bilərsiniz:",
    how: "necə?",
    untranslated: "",
    untranslatedLink: "",
    breadcrumb: "Naviqasiya",
    pager: "Mövzular arasında keçid",
    prev: "← Əvvəlki",
    next: "Növbəti →",
    edit: "GitHub-da redaktə et",
    footerCode: "Kod",
    footerContent: "məzmun",
    footerLicense: "lisenziyası ilə.",
    footerAnim: "Animasiyalar",
    footerMade: "ilə hazırlanıb.",
    footerAdd: "Mövzu əlavə et",
  },
  en: {
    langName: "English",
    siteDescription: "Math topics explained with animations",
    navTopics: "Topics",
    themeDark: "Dark",
    themeLight: "Light",
    themeLabel: "Toggle theme",
    catalogTitle: "Math topics",
    catalogIntro: "Short explanations, formulas and animations.",
    searchLabel: "Search topics",
    searchPlaceholder: "Search topics, e.g. derivative",
    all: "All",
    categories: "Categories",
    topicsCount: "topics",
    video: "videos",
    seeAll: "See all",
    nothingFound: "Nothing found. You can add this topic yourself:",
    how: "how?",
    untranslated: "topic(s) are not translated into English yet.",
    untranslatedLink: "Read them in Azerbaijani",
    breadcrumb: "Breadcrumb",
    pager: "Topic navigation",
    prev: "← Previous",
    next: "Next →",
    edit: "Edit on GitHub",
    footerCode: "Code",
    footerContent: "content",
    footerLicense: "license.",
    footerAnim: "Animations made with",
    footerMade: ".",
    footerAdd: "Add a topic",
  },
  ru: {
    langName: "Русский",
    siteDescription: "Темы по математике, объяснённые с помощью анимаций",
    navTopics: "Темы",
    themeDark: "Тёмная",
    themeLight: "Светлая",
    themeLabel: "Сменить тему",
    catalogTitle: "Темы по математике",
    catalogIntro: "Короткие объяснения, формулы и анимации.",
    searchLabel: "Поиск тем",
    searchPlaceholder: "Поиск тем, например: производная",
    all: "Все",
    categories: "Категории",
    topicsCount: "тем",
    video: "видео",
    seeAll: "Показать все",
    nothingFound: "Ничего не найдено. Вы можете добавить эту тему сами:",
    how: "как?",
    untranslated: "тем(ы) ещё не переведены на русский.",
    untranslatedLink: "Читать на азербайджанском",
    breadcrumb: "Навигация",
    pager: "Переход между темами",
    prev: "← Предыдущая",
    next: "Следующая →",
    edit: "Редактировать на GitHub",
    footerCode: "Код",
    footerContent: "содержимое",
    footerLicense: "лицензия.",
    footerAnim: "Анимации сделаны с помощью",
    footerMade: ".",
    footerAdd: "Добавить тему",
  },
  tr: {
    langName: "Türkçe",
    siteDescription: "Matematik konularının animasyonlarla anlatımı",
    navTopics: "Konular",
    themeDark: "Koyu",
    themeLight: "Açık",
    themeLabel: "Temayı değiştir",
    catalogTitle: "Matematik konuları",
    catalogIntro: "Kısa açıklamalar, formüller ve animasyonlar.",
    searchLabel: "Konu ara",
    searchPlaceholder: "Konu ara, örneğin: türev",
    all: "Tümü",
    categories: "Kategoriler",
    topicsCount: "konu",
    video: "video",
    seeAll: "Tümünü gör",
    nothingFound: "Hiçbir şey bulunamadı. Bu konuyu kendiniz ekleyebilirsiniz:",
    how: "nasıl?",
    untranslated: "konu henüz Türkçeye çevrilmedi.",
    untranslatedLink: "Azerbaycanca okuyun",
    breadcrumb: "Gezinti",
    pager: "Konular arasında geçiş",
    prev: "← Önceki",
    next: "Sonraki →",
    edit: "GitHub'da düzenle",
    footerCode: "Kod",
    footerContent: "içerik",
    footerLicense: "lisansıyla.",
    footerAnim: "Animasyonlar",
    footerMade: "ile hazırlandı.",
    footerAdd: "Konu ekle",
  },
} satisfies Record<Lang, Record<string, string>>;

export function t(lang: Lang) {
  return UI[lang];
}

/** Language-aware internal link: langUrl("en", "topics/x/") -> <base>/en/topics/x/ */
export function langUrl(lang: Lang, path = ""): string {
  const clean = path.replace(/^\//, "");
  return url(lang === DEFAULT_LANG ? clean : `${lang}/${clean}`);
}

/** Collection id "az/pythagorean-theorem" -> { lang, slug } */
export function splitId(id: string): { lang: Lang; slug: string } {
  const [lang, ...rest] = id.split("/");
  return { lang: lang as Lang, slug: rest.join("/") };
}
