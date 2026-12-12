import { render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { listing, page } from "@/lib/cms/testFixtures";

import PreviewView from "./PreviewView";

const { getPreviewPage, connection, listGuides } = vi.hoisted(() => ({
  getPreviewPage: vi.fn(),
  listGuides: vi.fn(),
  connection: vi.fn().mockResolvedValue(undefined),
}));
vi.mock("@/lib/getPreviewPage/getPreviewPage", () => ({ getPreviewPage }));
vi.mock("next/server", () => ({ connection }));
vi.mock("@/lib/listGuides/listGuides", () => ({ listGuides }));

const params = (query: Record<string, string | string[]>) => Promise.resolve(query);

describe("PreviewView", () => {
  afterEach(() => {
    getPreviewPage.mockReset();
    listGuides.mockReset();
    connection.mockClear();
  });

  it("always renders at request time, since drafts change on every edit", async () => {
    getPreviewPage.mockResolvedValue(page());
    await PreviewView({ searchParams: params({ content_type: "cms.articlepage", token: "t" }) });
    expect(connection).toHaveBeenCalledTimes(1);
    expect(connection.mock.invocationCallOrder[0]).toBeLessThan(getPreviewPage.mock.invocationCallOrder[0]);
  });

  it("renders the draft with the live site's templates", async () => {
    getPreviewPage.mockResolvedValue(page({ title: "Renting (draft)" }));
    render(await PreviewView({ searchParams: params({ content_type: "cms.articlepage", token: "t" }) }));
    expect(getPreviewPage).toHaveBeenCalledWith("cms.articlepage", "t");
    expect(screen.getByRole("heading", { level: 1, name: "Renting (draft)" })).toBeTruthy();
  });

  it("explains an expired preview link", async () => {
    getPreviewPage.mockResolvedValue(null);
    render(await PreviewView({ searchParams: params({ content_type: "cms.articlepage", token: "old" }) }));
    expect(screen.getByRole("heading", { name: "This preview has expired" })).toBeTruthy();
  });

  it("explains an incomplete preview link without calling the API", async () => {
    render(await PreviewView({ searchParams: params({ token: "t" }) }));
    expect(screen.getByRole("heading", { name: "This preview link is incomplete" })).toBeTruthy();
    expect(getPreviewPage).not.toHaveBeenCalled();
  });

  it("ignores repeated query parameters", async () => {
    render(await PreviewView({ searchParams: params({ content_type: ["a", "b"], token: "t" }) }));
    expect(screen.getByRole("heading", { name: "This preview link is incomplete" })).toBeTruthy();
  });

  it("shows a guides page draft over the live list of guides", async () => {
    getPreviewPage.mockResolvedValue(page({ type: "guides", title: "Tips (draft)", path: "/tips" }));
    listGuides.mockResolvedValue(listing());
    render(await PreviewView({ searchParams: params({ content_type: "cms.guidesindexpage", token: "t" }) }));
    expect(listGuides).toHaveBeenCalledWith("/tips");
    expect(screen.getByRole("navigation", { name: "Filter guides by topic" })).toBeTruthy();
  });

  it("shows a new, unsaved listing page without its guides", async () => {
    getPreviewPage.mockResolvedValue(page({ type: "guides", title: "New listing", path: null as unknown as string }));
    render(await PreviewView({ searchParams: params({ content_type: "cms.guidesindexpage", token: "t" }) }));
    expect(listGuides).not.toHaveBeenCalled();
    expect(screen.getByRole("heading", { name: "New listing" })).toBeTruthy();
  });

  it("does not load guides when previewing other pages", async () => {
    getPreviewPage.mockResolvedValue(page());
    await PreviewView({ searchParams: params({ content_type: "cms.articlepage", token: "t" }) });
    expect(listGuides).not.toHaveBeenCalled();
  });
});
