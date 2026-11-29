import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { listPages } from "./listPages";

const { cacheTag, cacheLife } = vi.hoisted(() => ({ cacheTag: vi.fn(), cacheLife: vi.fn() }));
vi.mock("next/cache", () => ({ cacheTag, cacheLife }));

const fetchMock = vi.fn();

describe("listPages", () => {
  beforeEach(() => {
    vi.stubEnv("API_INTERNAL_URL", "http://backend:8000");
    vi.stubGlobal("fetch", fetchMock);
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.unstubAllGlobals();
    fetchMock.mockReset();
    cacheTag.mockClear();
  });

  it("returns the indexable pages", async () => {
    const pages = [{ path: "/", title: "Home", type: "home", updated: null }];
    fetchMock.mockResolvedValue(new Response(JSON.stringify(pages), { status: 200 }));

    await expect(listPages()).resolves.toEqual(pages);
    expect(fetchMock).toHaveBeenCalledWith("http://backend:8000/api/cms/pages");
    expect(cacheTag).toHaveBeenCalledWith("cms");
  });

  it("throws on API errors", async () => {
    fetchMock.mockResolvedValue(new Response("boom", { status: 503 }));
    await expect(listPages()).rejects.toThrow("CMS API returned 503 for the page list");
  });
});
