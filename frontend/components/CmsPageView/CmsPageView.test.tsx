import { render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { page } from "@/lib/cms/testFixtures";

import CmsPageView from "./CmsPageView";

const { getPage, notFound } = vi.hoisted(() => ({
  getPage: vi.fn(),
  notFound: vi.fn(() => {
    throw new Error("NEXT_NOT_FOUND");
  }),
}));
vi.mock("@/lib/getPage/getPage", () => ({ getPage }));
vi.mock("next/navigation", () => ({ notFound }));

describe("CmsPageView", () => {
  afterEach(() => {
    getPage.mockReset();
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
});
