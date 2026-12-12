import { apiBaseUrl } from "@/lib/apiBaseUrl/apiBaseUrl";
import type { SiteNavigation } from "@/lib/cms/types";

export async function getNavigationPreview<Navigator extends keyof SiteNavigation>(
  navigator: Navigator, token: string,
): Promise<SiteNavigation[Navigator] | null> {
  const query = new URLSearchParams({ navigator, token });
  const response = await fetch(`${apiBaseUrl()}/api/cms/navigation/preview?${query}`, { cache: "no-store" });
  if (response.status === 404) return null;
  if (!response.ok) throw new Error(`CMS API returned ${response.status} for the ${navigator} preview`);
  return response.json();
}
