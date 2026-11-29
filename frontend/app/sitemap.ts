import type { MetadataRoute } from "next";
import { connection } from "next/server";

import { buildSitemap } from "@/lib/buildSitemap/buildSitemap";
import { listPages } from "@/lib/listPages/listPages";
import { siteUrl } from "@/lib/siteUrl/siteUrl";

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  // Build at request time: the build has no backend to ask for pages.
  await connection();
  return buildSitemap(await listPages(), siteUrl());
}
