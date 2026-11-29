import { render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { page } from "@/lib/cms/testFixtures";

import PreviewView from "./PreviewView";

const { getPreviewPage, connection } = vi.hoisted(() => ({
  getPreviewPage: vi.fn(),
  connection: vi.fn().mockResolvedValue(undefined),
}));
vi.mock("@/lib/getPreviewPage/getPreviewPage", () => ({ getPreviewPage }));
vi.mock("next/server", () => ({ connection }));

const params = (query: Record<string, string | string[]>) => Promise.resolve(query);

describe("PreviewView", () => {
  afterEach(() => {
    getPreviewPage.mockReset();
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
});
