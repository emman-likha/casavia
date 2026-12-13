import { fireEvent, render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import Navbar from "./Navbar";

const settings = {
  brand: "Casavia",
  links: [{ label: "Guides", href: "/guides" }],
  primary_action: { label: "Get in touch", href: "/#contact" },
  locale_label: "EN · International",
  locale_links: [],
};

describe("Navbar", () => {
  it.each([true, false, undefined])("only sticks when the setting is on (%s)", (sticky) => {
    render(<Navbar settings={{ ...settings, sticky }} />);

    expect(screen.getByRole("banner").classList.contains("site-navbar-sticky")).toBe(sticky === true);
  });

  it("renders the wordmark, primary links, and contact action", () => {
    render(<Navbar settings={settings} />);

    expect(screen.getByRole("link", { name: "Casavia home" }).getAttribute("href")).toBe("/");
    const primary = within(screen.getByRole("navigation", { name: "Primary" }));
    expect(primary.getByRole("link", { name: "Guides" }).getAttribute("href")).toBe("/guides");
    const actions = screen.getAllByRole("link", { name: "Get in touch" });
    expect(actions.map((link) => link.getAttribute("href"))).toEqual(["/#contact", "/#contact"]);
  });

  it("lets mobile readers expand the same links", () => {
    render(<Navbar settings={settings} />);
    fireEvent.click(screen.getByText("Menu"));

    const mobile = within(screen.getByRole("navigation", { name: "Mobile navigation" }));
    expect(mobile.getByRole("link", { name: "Guides" }).getAttribute("href")).toBe("/guides");
  });

  it("omits empty link groups and actions", () => {
    render(<Navbar settings={{ ...settings, links: [], primary_action: null }} />);

    expect(screen.queryByRole("navigation")).toBeNull();
    expect(screen.queryByRole("link", { name: "Get in touch" })).toBeNull();
  });
});
