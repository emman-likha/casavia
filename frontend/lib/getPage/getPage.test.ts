import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { getPage } from "./getPage";

const { cacheTag, cacheLife } = vi.hoisted(() => ({ cacheTag: vi.fn(), cacheLife: vi.fn() }));
vi.mock("next/cache", () => ({ cacheTag, cacheLife }));

const fetchMock = vi.fn();

describe("getPage", () => {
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

  it("fetches the page by path and returns its JSON", async () => {
    fetchMock.mockResolvedValue(new Response(JSON.stringify({ title: "Home" }), { status: 200 }));

    await expect(getPage("/")).resolves.toEqual({ title: "Home" });
    expect(fetchMock).toHaveBeenCalledWith("http://backend:8000/api/cms/page?path=%2F");
  });

  it("encodes nested paths", async () => {
    fetchMock.mockResolvedValue(new Response("{}", { status: 200 }));
    await getPage("/guides/lisbon");
    expect(fetchMock).toHaveBeenCalledWith("http://backend:8000/api/cms/page?path=%2Fguides%2Flisbon");
  });

  it("tags the cache so publishing in Wagtail can refresh it", async () => {
    fetchMock.mockResolvedValue(new Response("{}", { status: 200 }));
    await getPage("/");
    expect(cacheTag).toHaveBeenCalledWith("cms");
  });

  it("returns null when the CMS has no page at that path", async () => {
    fetchMock.mockResolvedValue(new Response("Not found", { status: 404 }));
    await expect(getPage("/nope")).resolves.toBeNull();
  });

  it("throws on other API errors so a broken backend isn't cached as 'not found'", async () => {
    fetchMock.mockResolvedValue(new Response("boom", { status: 500 }));
    await expect(getPage("/")).rejects.toThrow("CMS API returned 500 for /");
  });

  it("throws when the backend is unreachable", async () => {
    fetchMock.mockRejectedValue(new TypeError("fetch failed"));
    await expect(getPage("/")).rejects.toThrow("fetch failed");
  });
});
