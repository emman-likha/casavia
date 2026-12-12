import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import type { NavbarSettings } from "@/lib/cms/types";
import { getNavigation } from "@/lib/getNavigation/getNavigation";

import SiteFrame from "./SiteFrame";

vi.mock("@/components/Navbar/Navbar", () => ({ default: ({ settings }: { settings: NavbarSettings }) => <header>{settings.brand}</header> }));
vi.mock("@/components/Footer/Footer", () => ({ default: ({ navbar }: { navbar: NavbarSettings }) => <footer>{navbar.brand}</footer> }));
vi.mock("@/lib/getNavigation/getNavigation", () => ({ getNavigation: vi.fn() }));

const navbar: NavbarSettings = {
  brand: "Casavia", links: [], primary_action: null, locale_label: "English", locale_links: [],
};

beforeEach(() => {
  vi.mocked(getNavigation).mockResolvedValue({
    navbar,
    footer: { description: "", email: "", phone: "", address: "", explore_links: [], topic_links: [], social_links: [], legal_links: [] },
  });
});

describe("SiteFrame", () => {
  it("uses the saved navigation for regular pages", async () => {
    render(await SiteFrame({ children: "Homepage" }));

    expect(screen.getByRole("banner").textContent).toBe("Casavia");
    expect(screen.getByRole("main").textContent).toBe("Homepage");
    expect(screen.getByRole("contentinfo").textContent).toBe("Casavia");
  });
});
