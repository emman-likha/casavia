import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { listing } from "@/lib/cms/testFixtures";

import { listGuides } from "./listGuides";

const { cacheTag, cacheLife } = vi.hoisted(() => ({ cacheTag: vi.fn(), cacheLife: vi.fn() }));
vi.mock("next/cache", () => ({ cacheTag, cacheLife }));

const fetchMock = vi.fn();

describe("listGuides", () => {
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

  it("fetches one page of a listing's guides for a category", async () => {
    fetchMock.mockResolvedValue(new Response(JSON.stringify(listing()), { status: 200 }));

    await expect(listGuides("/tips", "buying", 2)).resolves.toEqual(listing());
    expect(fetchMock).toHaveBeenCalledWith(
      "http://backend:8000/api/cms/guides?path=%2Ftips&category=buying&page=2",
    );
    expect(cacheTag).toHaveBeenCalledWith("cms");
  });

  it("defaults to all guides, page 1", async () => {
    fetchMock.mockResolvedValue(new Response(JSON.stringify(listing()), { status: 200 }));
    await listGuides("/guides");
    expect(fetchMock).toHaveBeenCalledWith("http://backend:8000/api/cms/guides?path=%2Fguides&category=&page=1");
  });

  it("returns null for an unknown category or page", async () => {
    fetchMock.mockResolvedValue(new Response("", { status: 404 }));
    await expect(listGuides("/guides", "castles")).resolves.toBeNull();
  });

  it("throws on API errors", async () => {
    fetchMock.mockResolvedValue(new Response("boom", { status: 503 }));
    await expect(listGuides("/guides")).rejects.toThrow("CMS API returned 503 for the guides listing");
  });
});
