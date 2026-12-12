import { describe, expect, it } from "vitest";

import type { CmsPage } from "@/lib/cms/types";

import { buildMetadata } from "./buildMetadata";

const page: CmsPage = {
  id: 4,
  type: "article",
  title: "Buying abroad",
  path: "/buying-abroad",
  intro: "",
  category: null,
  image: null,
  updated: "2026-03-12T09:30:00+00:00",
  hero_image: null,
  hero_caption: "",
  reading_minutes: 1,
  breadcrumbs: [],
  body: [],
  seo: {
    title: "Buying property abroad",
    description: "A guide.",
    canonical: null,
    noindex: false,
    og_image: "http://cms.test/media/og.png",
  },
};

describe("buildMetadata", () => {
  it("maps Wagtail's SEO fields", () => {
    const metadata = buildMetadata(page);
    expect(metadata.title).toBe("Buying property abroad");
    expect(metadata.description).toBe("A guide.");
    expect(metadata.alternates?.canonical).toBe("/buying-abroad");
    expect(metadata.robots).toBeUndefined();
    expect(metadata.openGraph?.images).toEqual(["http://cms.test/media/og.png"]);
  });

  it("uses the editor's canonical URL when set", () => {
    const metadata = buildMetadata({ ...page, seo: { ...page.seo, canonical: "https://example.com/x" } });
    expect(metadata.alternates?.canonical).toBe("https://example.com/x");
  });

  it("hides noindex pages from search engines", () => {
    const metadata = buildMetadata({ ...page, seo: { ...page.seo, noindex: true } });
    expect(metadata.robots).toEqual({ index: false, follow: false });
  });

  it("omits the description and image when empty", () => {
    const metadata = buildMetadata({ ...page, seo: { ...page.seo, description: "", og_image: null } });
    expect(metadata.description).toBeUndefined();
    expect(metadata.openGraph?.images).toEqual([]);
  });
});
