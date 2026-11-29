import { cacheLife, cacheTag } from "next/cache";

import { apiBaseUrl } from "@/lib/apiBaseUrl/apiBaseUrl";
import { CMS_CACHE_TAG } from "@/lib/cms/cacheTag";
import type { PageSummary } from "@/lib/cms/types";

/** Every page search engines may index, for the sitemap. Cached until Wagtail publishes. */
export async function listPages(): Promise<PageSummary[]> {
  "use cache";
  cacheTag(CMS_CACHE_TAG);
  cacheLife("max");

  const res = await fetch(`${apiBaseUrl()}/api/cms/pages`);
  if (!res.ok) throw new Error(`CMS API returned ${res.status} for the page list`);
  return res.json();
}
