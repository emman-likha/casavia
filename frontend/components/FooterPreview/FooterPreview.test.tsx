import { render, screen, within } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import type { SiteNavigation } from "@/lib/cms/types";
import { getNavigation } from "@/lib/getNavigation/getNavigation";
import { getNavigationPreview } from "@/lib/getNavigationPreview/getNavigationPreview";

import FooterPreview from "./FooterPreview";

vi.mock("next/server", () => ({ connection: vi.fn() }));
vi.mock("@/lib/getNavigation/getNavigation", () => ({ getNavigation: vi.fn() }));
vi.mock("@/lib/getNavigationPreview/getNavigationPreview", () => ({ getNavigationPreview: vi.fn() }));

const saved: SiteNavigation = {
  navbar: { brand: "Casavia", links: [], primary_action: null, locale_label: "English", locale_links: [] },
  footer: {
    description: "Public footer", email: "", phone: "", address: "",
    explore_links: [], topic_links: [], social_links: [], legal_links: [],
  },
};

beforeEach(() => vi.resetAllMocks());

describe("FooterPreview", () => {
  it("renders the draft Footer by itself with the saved brand and locale", async () => {
    vi.mocked(getNavigation).mockResolvedValue(saved);
    vi.mocked(getNavigationPreview).mockResolvedValue({
      ...saved.footer, description: "Draft footer", email: "draft@example.com",
    });

    render(await FooterPreview({ searchParams: Promise.resolve({ token: "draft" }) }));

    expect(getNavigationPreview).toHaveBeenCalledWith("footer", "draft");
    const footer = within(await screen.findByRole("contentinfo"));
    expect(footer.getByText("Draft footer")).toBeTruthy();
    expect(footer.getByRole("link", { name: "Casavia home" })).toBeTruthy();
    expect(footer.getByLabelText("Language and region: English")).toBeTruthy();
    expect(footer.getByRole("link", { name: "draft@example.com" }).getAttribute("href")).toBe("mailto:draft@example.com");
    expect(screen.queryByText("Public footer")).toBeNull();
    expect(screen.queryByRole("banner")).toBeNull();
    expect(screen.queryByRole("main")).toBeNull();
  });

  it.each([undefined, ["multiple", "tokens"], "expired"])("explains an unavailable preview for token %s", async (token) => {
    vi.mocked(getNavigationPreview).mockResolvedValue(null);

    render(await FooterPreview({ searchParams: Promise.resolve({ token }) }));

    expect(screen.getByRole("heading", { name: "Footer preview unavailable" })).toBeTruthy();
    expect(getNavigation).not.toHaveBeenCalled();
  });
});
