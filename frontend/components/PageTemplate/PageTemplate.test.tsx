import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { page } from "@/lib/cms/testFixtures";

import PageTemplate from "./PageTemplate";

describe("PageTemplate", () => {
  it("uses the home layout for the home page", () => {
    render(<PageTemplate page={page({ type: "home", title: "Casavia" })} />);
    expect(screen.getByRole("heading", { level: 1 }).className).toContain("sr-only");
  });

  it("uses the article layout for articles and unknown types", () => {
    render(<PageTemplate page={page({ type: "landingpage", title: "Offers" })} />);
    expect(screen.getByRole("navigation", { name: "Breadcrumb" })).toBeTruthy();
  });
});
