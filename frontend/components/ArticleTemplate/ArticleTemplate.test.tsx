import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { page } from "@/lib/cms/testFixtures";

import ArticleTemplate from "./ArticleTemplate";

describe("ArticleTemplate", () => {
  it("renders title as the only H1, intro, date, hero image and body", () => {
    render(
      <ArticleTemplate
        page={page({ body: [{ type: "rich_text", id: "a", value: "<h2>Deposits</h2>" }] })}
      />,
    );
    expect(screen.getAllByRole("heading", { level: 1 }).map((h) => h.textContent)).toEqual([
      "Renting in Singapore",
    ]);
    expect(screen.getByText("Deposits, agent fees and lease terms.")).toBeTruthy();
    expect(screen.getByText("04 Nov 2026").tagName).toBe("TIME");
    expect(screen.getByRole("img", { name: "Sunlit courtyard" })).toBeTruthy();
    expect(screen.getByRole("heading", { level: 2, name: "Deposits" })).toBeTruthy();
  });

  it("renders the breadcrumb trail from the API", () => {
    const breadcrumbs = [
      { title: "Home", path: "/" },
      { title: "Guides", path: "/guides" },
      { title: "Buying", path: "/guides?category=buying" },
    ];
    render(<ArticleTemplate page={page({ breadcrumbs })} />);
    const nav = screen.getByRole("navigation", { name: "Breadcrumb" });
    expect(nav.querySelector('a[href="/"]')?.textContent).toBe("Home");
    expect(nav.querySelector('a[aria-current="page"]')?.getAttribute("href")).toBe("/guides?category=buying");
  });

  it("shows category, reading time and hero caption", () => {
    render(<ArticleTemplate page={page({ hero_caption: "A courtyard home." })} />);
    expect(screen.getByText("Renting")).toBeTruthy();
    expect(screen.getByText("4 min read")).toBeTruthy();
    expect(screen.getByText("A courtyard home.").tagName).toBe("FIGCAPTION");
  });

  it("handles a page without intro, date, image, category or reading time", () => {
    render(
      <ArticleTemplate
        page={page({ intro: "", updated: null, hero_image: null, category: null, reading_minutes: null })}
      />,
    );
    expect(screen.queryByRole("img")).toBeNull();
    expect(screen.queryByRole("figure")).toBeNull();
    expect(screen.queryByText(/Updated/)).toBeNull();
    expect(screen.queryByText(/min read/)).toBeNull();
    expect(screen.queryByText("Renting")).toBeNull();
  });
});
