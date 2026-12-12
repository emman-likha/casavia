import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import Breadcrumbs from "./Breadcrumbs";

const items = [
  { title: "Home", path: "/" },
  { title: "Guides", path: "/guides" },
  { title: "Buying", path: "/guides?category=buying" },
];

describe("Breadcrumbs", () => {
  it("links every step in order", () => {
    render(<Breadcrumbs items={items} />);
    const links = screen.getAllByRole("link");
    expect(links.map((link) => link.textContent)).toEqual(["Home", "Guides", "Buying"]);
    expect(links.map((link) => link.getAttribute("href"))).toEqual(["/", "/guides", "/guides?category=buying"]);
  });

  it("marks only the last step as the current location", () => {
    render(<Breadcrumbs items={items} />);
    const current = screen.getAllByRole("link").filter((link) => link.getAttribute("aria-current") === "page");
    expect(current.map((link) => link.textContent)).toEqual(["Buying"]);
  });

  it("renders nothing without items", () => {
    const { container } = render(<Breadcrumbs items={[]} />);
    expect(container.innerHTML).toBe("");
  });
});
