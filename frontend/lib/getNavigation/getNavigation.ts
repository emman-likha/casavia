import { cacheLife, cacheTag } from "next/cache";

import { apiBaseUrl } from "@/lib/apiBaseUrl/apiBaseUrl";
import { CMS_CACHE_TAG } from "@/lib/cms/cacheTag";
import type { SiteNavigation } from "@/lib/cms/types";

const fallbackNavigation: SiteNavigation = {
  navbar: {
    brand: "Casavia",
    sticky: false,
    links: [{ label: "Guides", href: "/guides" }],
    primary_action: null,
    locale_label: "EN · International",
    locale_links: [],
  },
  footer: {
    description: "",
    email: "",
    phone: "",
    address: "",
    explore_links: [{ label: "Guides", href: "/guides" }],
    topic_links: [],
    social_links: [],
    legal_links: [],
  },
};

export async function getNavigation(): Promise<SiteNavigation> {
  "use cache";
  cacheTag(CMS_CACHE_TAG);
  cacheLife("minutes");

  try {
    const response = await fetch(`${apiBaseUrl()}/api/cms/navigation`, { signal: AbortSignal.timeout(3000) });
    if (response.ok) {
      const navigation: SiteNavigation | null = await response.json();
      if (navigation?.navbar && navigation.footer) return navigation;
    }
  } catch {
    // Keep basic navigation usable during a CMS outage or a frontend-only build.
  }

  return fallbackNavigation;
}
