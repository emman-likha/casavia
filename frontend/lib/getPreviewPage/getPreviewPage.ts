import { apiBaseUrl } from "@/lib/apiBaseUrl/apiBaseUrl";
import type { CmsPage } from "@/lib/cms/types";

/**
 * The unsaved draft an editor is previewing in Wagtail. Never cached: every keystroke in the
 * editor creates a new token. Returns null when the token is invalid or has expired.
 */
export async function getPreviewPage(contentType: string, token: string): Promise<CmsPage | null> {
  const query = new URLSearchParams({ content_type: contentType, token });
  const res = await fetch(`${apiBaseUrl()}/api/cms/preview?${query}`, { cache: "no-store" });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`CMS API returned ${res.status} for a preview`);
  return res.json();
}
