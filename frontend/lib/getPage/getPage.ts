import { cacheLife, cacheTag } from "next/cache";

import { apiBaseUrl } from "@/lib/apiBaseUrl/apiBaseUrl";
import { CMS_CACHE_TAG } from "@/lib/cms/cacheTag";
import type { CmsPage } from "@/lib/cms/types";

/**
 * One page from Wagtail by its frontend path ("/", "/renting-in-singapore").
 * Cached until Wagtail publishes a change (see app/api/revalidate).
 * Returns null for unknown paths; throws on any other failure so errors are never cached.
 */
export async function getPage(path: string): Promise<CmsPage | null> {
  "use cache";
  cacheTag(CMS_CACHE_TAG);
  cacheLife("max");

  const res = await fetch(`${apiBaseUrl()}/api/cms/page?path=${encodeURIComponent(path)}`);
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`CMS API returned ${res.status} for ${path}`);
  return res.json();
}
