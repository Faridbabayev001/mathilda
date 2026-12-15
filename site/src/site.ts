// Site-wide constants. GITHUB_REPOSITORY is set automatically in GitHub Actions.
export const REPO = process.env.GITHUB_REPOSITORY || "Faridbabayev001/mathilda";
export const REPO_URL = `https://github.com/${REPO}`;
export const SITE_TITLE = "Mathilda";

/** Builds an internal link that respects the Astro `base`. */
export function url(path = ""): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, "");
  const clean = path.replace(/^\//, "");
  return `${base}/${clean}`;
}
