import { cacheLife, cacheTag } from "next/cache";

import { apiBaseUrl } from "@/lib/apiBaseUrl/apiBaseUrl";
import { CMS_CACHE_TAG } from "@/lib/cms/cacheTag";
import type { GuidesListing } from "@/lib/cms/types";

/**
 * One page of the article listing at path (/guides, /tips, ...), optionally filtered by category.
 * Cached until Wagtail publishes. Returns null for an unknown listing or category, or a page past
 * the end; throws on any other failure.
 */
export async function listGuides(path: string, category = "", page = 1): Promise<GuidesListing | null> {
  "use cache";
  cacheTag(CMS_CACHE_TAG);
  cacheLife("max");

  const params = new URLSearchParams({ path, category, page: String(page) });
  const res = await fetch(`${apiBaseUrl()}/api/cms/guides?${params}`);
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`CMS API returned ${res.status} for the guides listing`);
  return res.json();
}
