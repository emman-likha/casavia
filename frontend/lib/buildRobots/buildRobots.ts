import type { MetadataRoute } from "next";

/** robots.txt: allow everything and point crawlers to the sitemap. */
export function buildRobots(site: string): MetadataRoute.Robots {
  return { rules: { userAgent: "*", allow: "/" }, sitemap: `${site}/sitemap.xml` };
}
