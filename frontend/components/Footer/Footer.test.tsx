import { render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import Footer from "./Footer";

const navbar = { brand: "Casavia", links: [], primary_action: null, locale_label: "EN · International", locale_links: [] };
const settings = {
  description: "Property guides and local insight",
  email: "hello@example.com",
  phone: "+63 2 1234 5678",
  address: "Manila, Philippines",
  explore_links: [{ label: "Guides", href: "/guides" }],
  topic_links: [{ label: "Buying", href: "/guides?category=buying" }],
  social_links: [{ label: "Instagram", href: "https://www.instagram.com/" }],
  legal_links: [{ label: "Privacy policy", href: "/privacy" }],
};

describe("Footer", () => {
  it("renders the configured contact, topic, social and legal links", () => {
    render(<Footer settings={settings} navbar={navbar} year={2026} />);

    const footer = within(screen.getByRole("contentinfo"));
    expect(footer.getByRole("navigation", { name: "Explore" })).toBeTruthy();
    expect(footer.getByRole("link", { name: "Buying" }).getAttribute("href")).toBe("/guides?category=buying");
    expect(footer.getByRole("link", { name: "hello@example.com" }).getAttribute("href")).toBe("mailto:hello@example.com");
    expect(footer.getByRole("link", { name: "+63 2 1234 5678" }).getAttribute("href")).toBe("tel:+63212345678");
    expect(footer.getByText("Manila, Philippines")).toBeTruthy();
    expect(footer.getByRole("link", { name: "Instagram" })).toBeTruthy();
    expect(footer.getByRole("link", { name: "Privacy policy" })).toBeTruthy();
  });

  it("leaves optional areas empty when no real contact or links are configured", () => {
    const empty = { ...settings, email: "", phone: "", address: "", topic_links: [], social_links: [], legal_links: [] };
    render(<Footer settings={empty} navbar={navbar} year={2026} />);

    expect(screen.queryByRole("navigation", { name: "Topics" })).toBeNull();
    expect(screen.queryByRole("list", { name: "Social links" })).toBeNull();
    expect(screen.queryByRole("list", { name: "Legal links" })).toBeNull();
  });
});
