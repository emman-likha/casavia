import { render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { card, listing, page } from "@/lib/cms/testFixtures";

import GuidesTemplate from "./GuidesTemplate";

const guidesPage = (overrides = {}) =>
  page({
    type: "guides",
    title: "Guides",
    path: "/guides",
    intro: "Practical, independent advice.",
    breadcrumbs: [
      { title: "Home", path: "/" },
      { title: "Guides", path: "/guides" },
    ],
    ...overrides,
  });

describe("GuidesTemplate", () => {
  it("renders the title as the only H1, the intro and a card per guide", () => {
    render(<GuidesTemplate page={guidesPage()} listing={listing({ items: [card(), card({ id: 8, title: "Mortgage basics" })] })} />);
    expect(screen.getAllByRole("heading", { level: 1 }).map((h) => h.textContent)).toEqual(["Guides"]);
    expect(screen.getByText("Practical, independent advice.")).toBeTruthy();
    expect(screen.getAllByRole("heading", { level: 2 }).map((h) => h.textContent)).toEqual([
      "Renting in Singapore",
      "Mortgage basics",
    ]);
  });

  it("shows a chip per category and marks the active one", () => {
    render(<GuidesTemplate page={guidesPage()} listing={listing({ category: "renting" })} />);
    const chips = within(screen.getByRole("navigation", { name: "Filter guides by topic" })).getAllByRole("link");
    expect(chips.map((chip) => [chip.textContent, chip.getAttribute("href")])).toEqual([
      ["All guides", "/guides"],
      ["Buying", "/guides?category=buying"],
      ["Renting", "/guides?category=renting"],
    ]);
    expect(chips.filter((chip) => chip.getAttribute("aria-current") === "page").map((c) => c.textContent)).toEqual([
      "Renting",
    ]);
  });

  it("paginates within the current category", () => {
    render(<GuidesTemplate page={guidesPage()} listing={listing({ category: "buying", page: 2, pages: 3 })} />);
    const nav = screen.getByRole("navigation", { name: "Pagination" });
    expect(within(nav).getByRole("link", { name: "Previous" }).getAttribute("href")).toBe("/guides?category=buying");
    expect(within(nav).getByRole("link", { name: "Next" }).getAttribute("href")).toBe("/guides?category=buying&page=3");
    expect(within(nav).getByText("2").getAttribute("aria-current")).toBe("page");
  });

  it("hides pagination when everything fits on one page", () => {
    render(<GuidesTemplate page={guidesPage()} listing={listing()} />);
    expect(screen.queryByRole("navigation", { name: "Pagination" })).toBeNull();
  });

  it("explains an empty category and links back to all guides", () => {
    render(<GuidesTemplate page={guidesPage()} listing={listing({ items: [], total: 0, category: "buying" })} />);
    expect(screen.getByText(/No guides on this topic yet/)).toBeTruthy();
    expect(screen.getByRole("link", { name: "See all guides" }).getAttribute("href")).toBe("/guides");
  });

  it("renders the page's body blocks below the grid", () => {
    render(
      <GuidesTemplate page={guidesPage({ body: [{ type: "rich_text", id: "a", value: "<h2>Need help?</h2>" }] })} listing={listing()} />,
    );
    expect(screen.getByRole("heading", { level: 2, name: "Need help?" })).toBeTruthy();
  });
});
