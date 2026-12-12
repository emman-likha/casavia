import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { card } from "@/lib/cms/testFixtures";
import type { FeaturedGuidesValue } from "@/lib/cms/types";

import FeaturedGuidesBlock from "./FeaturedGuidesBlock";

const value: FeaturedGuidesValue = {
  heading: "Latest guides",
  featured_guide: card({ id: 1, title: "Featured one", path: "/featured" }),
  mode: "latest",
  source: "all",
  source_page: null,
  guides: [card({ id: 2, title: "Second", path: "/second" }), card({ id: 3, title: "Third", path: "/third" })],
  count: 6,
  view_all: { label: "View all guides", href: "/guides", external: false },
};

describe("FeaturedGuidesBlock", () => {
  it("renders the heading, featured guide, grid and view-all link", () => {
    render(<FeaturedGuidesBlock value={value} />);
    expect(screen.getByRole("heading", { level: 2, name: "Latest guides" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Featured one" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Second" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Third" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "View all guides" }).getAttribute("href")).toBe("/guides");
  });

  it("works without a featured guide or view-all link", () => {
    render(<FeaturedGuidesBlock value={{ ...value, featured_guide: null, view_all: null }} />);
    expect(screen.getAllByRole("article")).toHaveLength(2);
  });

  it("renders nothing when there are no guides at all", () => {
    const { container } = render(
      <FeaturedGuidesBlock value={{ ...value, featured_guide: null, guides: [] }} />,
    );
    expect(container.innerHTML).toBe("");
  });
});
