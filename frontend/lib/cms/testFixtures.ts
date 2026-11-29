// Sample CMS API data for unit tests. Mirrors backend/cms/serializers.py output.
import type { CmsImage, CmsPage, PageCard } from "./types";

export const image: CmsImage = {
  url: "http://cms.test/media/images/courtyard.width-1600.jpg",
  width: 1600,
  height: 900,
  alt: "Sunlit courtyard",
};

export function card(overrides: Partial<PageCard> = {}): PageCard {
  return {
    id: 7,
    type: "article",
    title: "Renting in Singapore",
    path: "/renting-in-singapore",
    intro: "Deposits, agent fees and lease terms.",
    image,
    updated: "2026-11-04T10:00:00+00:00",
    ...overrides,
  };
}

export function page(overrides: Partial<CmsPage> = {}): CmsPage {
  return {
    ...card(),
    hero_image: image,
    body: [],
    seo: { title: "Renting in Singapore", description: "", canonical: null, noindex: false, og_image: null },
    ...overrides,
  };
}
