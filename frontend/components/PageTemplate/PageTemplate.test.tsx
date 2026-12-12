import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { listing, page } from "@/lib/cms/testFixtures";

import PageTemplate from "./PageTemplate";

describe("PageTemplate", () => {
  it("uses the home layout for the home page", () => {
    render(<PageTemplate page={page({ type: "home", title: "Casavia" })} />);
    expect(screen.getByRole("heading", { level: 1 }).className).toContain("sr-only");
  });

  it("uses the guides layout for the guides page", () => {
    render(<PageTemplate page={page({ type: "guides", title: "Guides" })} listing={listing()} />);
    expect(screen.getByRole("navigation", { name: "Filter guides by topic" })).toBeTruthy();
  });

  it("falls back to the article layout for a guides page without a listing", () => {
    render(<PageTemplate page={page({ type: "guides", title: "Guides" })} />);
    expect(screen.queryByRole("navigation", { name: "Filter guides by topic" })).toBeNull();
    expect(screen.getByRole("heading", { level: 1, name: "Guides" })).toBeTruthy();
  });

  it("uses the article layout for articles and unknown types", () => {
    render(<PageTemplate page={page({ type: "landingpage", title: "Offers" })} />);
    expect(screen.getByRole("navigation", { name: "Breadcrumb" })).toBeTruthy();
  });
});
