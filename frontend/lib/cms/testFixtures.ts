// Sample CMS API data for unit tests. Mirrors backend/cms/serializers.py output.
import type { CmsImage, CmsPage, GuidesListing, PageCard } from "./types";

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
    category: { value: "renting", label: "Renting" },
    image,
    updated: "2026-11-04T10:00:00+00:00",
    ...overrides,
  };
}

export function page(overrides: Partial<CmsPage> = {}): CmsPage {
  return {
    ...card(),
    hero_image: image,
    hero_caption: "",
    reading_minutes: 4,
    breadcrumbs: [
      { title: "Home", path: "/" },
      { title: "Renting in Singapore", path: "/renting-in-singapore" },
    ],
    body: [],
    seo: { title: "Renting in Singapore", description: "", canonical: null, noindex: false, og_image: null },
    ...overrides,
  };
}

export const categories = [
  { value: "buying", label: "Buying" },
  { value: "renting", label: "Renting" },
];

export function listing(overrides: Partial<GuidesListing> = {}): GuidesListing {
  return { items: [card()], total: 1, page: 1, pages: 1, category: "", categories, ...overrides };
}
