import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { getPreviewPage } from "./getPreviewPage";

const fetchMock = vi.fn();

describe("getPreviewPage", () => {
  beforeEach(() => {
    vi.stubEnv("API_INTERNAL_URL", "http://backend:8000");
    vi.stubGlobal("fetch", fetchMock);
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    vi.unstubAllGlobals();
    fetchMock.mockReset();
  });

  it("fetches the draft for the preview token, never from cache", async () => {
    fetchMock.mockResolvedValue(new Response(JSON.stringify({ title: "Draft" }), { status: 200 }));

    await expect(getPreviewPage("cms.articlepage", "id=4:abc:sig")).resolves.toEqual({ title: "Draft" });
    expect(fetchMock).toHaveBeenCalledWith(
      "http://backend:8000/api/cms/preview?content_type=cms.articlepage&token=id%3D4%3Aabc%3Asig",
      { cache: "no-store" },
    );
  });

  it("returns null for an invalid or expired token", async () => {
    fetchMock.mockResolvedValue(new Response("Not found", { status: 404 }));
    await expect(getPreviewPage("cms.articlepage", "old")).resolves.toBeNull();
  });

  it("throws on other API errors", async () => {
    fetchMock.mockResolvedValue(new Response("boom", { status: 500 }));
    await expect(getPreviewPage("cms.articlepage", "t")).rejects.toThrow("CMS API returned 500 for a preview");
  });
});
