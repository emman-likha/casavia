import type { MetadataRoute } from "next";

import type { PageSummary } from "@/lib/cms/types";

/** Sitemap entries for every indexable CMS page (the API already leaves out "noindex" pages). */
export function buildSitemap(pages: PageSummary[], site: string): MetadataRoute.Sitemap {
  return pages.map((page) => {
    const url = page.path === "/" ? site : `${site}${page.path}`;
    return page.updated ? { url, lastModified: page.updated } : { url };
  });
}
