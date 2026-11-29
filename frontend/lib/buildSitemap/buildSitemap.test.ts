import { describe, expect, it } from "vitest";

import { buildSitemap } from "./buildSitemap";

describe("buildSitemap", () => {
  it("turns CMS pages into absolute sitemap entries", () => {
    const entries = buildSitemap(
      [
        { path: "/", title: "Home", type: "home", updated: null },
        { path: "/renting", title: "Renting", type: "article", updated: "2026-11-04T10:00:00+00:00" },
      ],
      "https://casavia.example",
    );
    expect(entries).toEqual([
      { url: "https://casavia.example" },
      { url: "https://casavia.example/renting", lastModified: "2026-11-04T10:00:00+00:00" },
    ]);
  });

  it("is empty when the CMS has no pages", () => {
    expect(buildSitemap([], "https://casavia.example")).toEqual([]);
  });
});
