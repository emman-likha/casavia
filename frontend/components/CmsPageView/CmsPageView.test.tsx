import { render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { listing, page } from "@/lib/cms/testFixtures";

import CmsPageView from "./CmsPageView";

const { getPage, listGuides, notFound } = vi.hoisted(() => ({
  getPage: vi.fn(),
  listGuides: vi.fn(),
  notFound: vi.fn(() => {
    throw new Error("NEXT_NOT_FOUND");
  }),
}));
vi.mock("@/lib/getPage/getPage", () => ({ getPage }));
vi.mock("@/lib/listGuides/listGuides", () => ({ listGuides }));
vi.mock("next/navigation", () => ({ notFound }));

describe("CmsPageView", () => {
  afterEach(() => {
    getPage.mockReset();
    listGuides.mockReset();
  });

  it("loads the page for the route's slug and renders it", async () => {
    getPage.mockResolvedValue(page());
    render(await CmsPageView({ params: Promise.resolve({ slug: ["renting-in-singapore"] }) }));
    expect(getPage).toHaveBeenCalledWith("/renting-in-singapore");
    expect(screen.getByRole("heading", { level: 1, name: "Renting in Singapore" })).toBeTruthy();
  });

  it("loads the home page when there is no slug", async () => {
    getPage.mockResolvedValue(page({ type: "home", title: "Casavia" }));
    await CmsPageView({ params: Promise.resolve({}) });
    expect(getPage).toHaveBeenCalledWith("/");
  });

  it("shows the 404 page for unknown paths", async () => {
    getPage.mockResolvedValue(null);
    await expect(CmsPageView({ params: Promise.resolve({ slug: ["nope"] }) })).rejects.toThrow("NEXT_NOT_FOUND");
  });

  it("does not load guides for other pages", async () => {
    getPage.mockResolvedValue(page());
    await CmsPageView({ params: Promise.resolve({ slug: ["renting"] }), searchParams: Promise.resolve({ page: "2" }) });
    expect(listGuides).not.toHaveBeenCalled();
  });

  it("loads the guides for the guides page's category and page query", async () => {
    getPage.mockResolvedValue(page({ type: "guides", title: "Guides", path: "/guides" }));
    listGuides.mockResolvedValue(listing({ category: "buying", page: 2, pages: 2 }));
    render(
      await CmsPageView({
        params: Promise.resolve({ slug: ["guides"] }),
        searchParams: Promise.resolve({ category: "buying", page: "2" }),
      }),
    );
    expect(listGuides).toHaveBeenCalledWith("/guides", "buying", 2);
    expect(screen.getByRole("navigation", { name: "Filter guides by topic" })).toBeTruthy();
  });

  it("defaults a listing page to all of its guides, page 1", async () => {
    getPage.mockResolvedValue(page({ type: "guides", path: "/tips" }));
    listGuides.mockResolvedValue(listing());
    await CmsPageView({ params: Promise.resolve({ slug: ["tips"] }) });
    expect(listGuides).toHaveBeenCalledWith("/tips", "", 1);
  });

  it.each(["0", "abc", "1.5"])("shows the 404 page for page=%s", async (pageQuery) => {
    getPage.mockResolvedValue(page({ type: "guides" }));
    await expect(
      CmsPageView({ params: Promise.resolve({ slug: ["guides"] }), searchParams: Promise.resolve({ page: pageQuery }) }),
    ).rejects.toThrow("NEXT_NOT_FOUND");
    expect(listGuides).not.toHaveBeenCalled();
  });

  it("shows the 404 page for an unknown category", async () => {
    getPage.mockResolvedValue(page({ type: "guides" }));
    listGuides.mockResolvedValue(null);
    await expect(
      CmsPageView({ params: Promise.resolve({ slug: ["guides"] }), searchParams: Promise.resolve({ category: "castles" }) }),
    ).rejects.toThrow("NEXT_NOT_FOUND");
  });
});
