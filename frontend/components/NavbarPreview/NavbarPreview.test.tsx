import { render, screen, within } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import type { NavbarSettings } from "@/lib/cms/types";
import { getNavigationPreview } from "@/lib/getNavigationPreview/getNavigationPreview";

import NavbarPreview from "./NavbarPreview";

vi.mock("next/server", () => ({ connection: vi.fn() }));
vi.mock("@/lib/getNavigationPreview/getNavigationPreview", () => ({ getNavigationPreview: vi.fn() }));
const navbar: NavbarSettings = {
  brand: "Draft Casavia",
  links: [{ label: "Draft guide", href: "/guides" }],
  primary_action: null,
  locale_label: "English",
  locale_links: [],
};

beforeEach(() => vi.resetAllMocks());

describe("NavbarPreview", () => {
  it("renders the unsaved Navbar as a standalone preview", async () => {
    vi.mocked(getNavigationPreview).mockResolvedValue(navbar);

    render(await NavbarPreview({ searchParams: Promise.resolve({ token: "draft" }) }));

    expect(getNavigationPreview).toHaveBeenCalledWith("navbar", "draft");
    const header = within(screen.getByRole("banner"));
    expect(header.getByRole("link", { name: "Draft Casavia home" })).toBeTruthy();
    expect(header.getByRole("navigation", { name: "Primary" }).textContent).toBe("Draft guide");
    expect(header.getByText("Menu")).toBeTruthy();
    expect(screen.queryByRole("main")).toBeNull();
    expect(screen.queryByRole("contentinfo")).toBeNull();
  });

  it.each([undefined, ["a", "b"], "expired"])("explains an unavailable preview for token %s", async (token) => {
    vi.mocked(getNavigationPreview).mockResolvedValue(null);

    render(await NavbarPreview({ searchParams: Promise.resolve({ token }) }));

    expect(screen.getByRole("heading", { name: "Navbar preview unavailable" })).toBeTruthy();
    expect(screen.queryByRole("banner")).toBeNull();
  });
});
