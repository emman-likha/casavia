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

  it("links back home in the breadcrumb", () => {
    render(<ArticleTemplate page={page()} />);
    const nav = screen.getByRole("navigation", { name: "Breadcrumb" });
    expect(nav.querySelector('a[href="/"]')?.textContent).toBe("Home");
  });

  it("handles a page without intro, date or image", () => {
    render(<ArticleTemplate page={page({ intro: "", updated: null, hero_image: null })} />);
    expect(screen.queryByRole("img")).toBeNull();
    expect(screen.queryByText(/Updated/)).toBeNull();
  });
});
