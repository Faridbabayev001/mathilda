// robots.txt pointing to the sitemap. Search engines only read it at the domain root,
// so it takes effect with a custom domain; on <user>.github.io/<repo>/ submit the sitemap in Search Console.
import type { APIRoute } from "astro";

export const GET: APIRoute = ({ site }) => {
  const sitemap = new URL(`${import.meta.env.BASE_URL.replace(/\/$/, "")}/sitemap-index.xml`, site).href;
  return new Response(`User-agent: *\nAllow: /\n\nSitemap: ${sitemap}\n`, {
    headers: { "Content-Type": "text/plain; charset=utf-8" },
  });
};
