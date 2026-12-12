import { afterEach, describe, expect, it, vi } from "vitest";

import { getNavigationPreview } from "./getNavigationPreview";

afterEach(() => vi.unstubAllGlobals());

describe("getNavigationPreview", () => {
  it.each(["navbar", "footer"] as const)("fetches the %s draft with its encoded token and disables caching", async (navigator) => {
    const data = navigator === "navbar" ? { brand: "Draft Casavia" } : { description: "Draft footer" };
    const fetchMock = vi.fn().mockResolvedValue(Response.json(data));
    vi.stubGlobal("fetch", fetchMock);

    expect(await getNavigationPreview(navigator, "token+one")).toEqual(data);
    expect(fetchMock).toHaveBeenCalledWith(expect.stringContaining(`/navigation/preview?navigator=${navigator}&token=token%2Bone`), {
      cache: "no-store",
    });
  });

  it("reports an unavailable draft when the CMS rejects its token", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(null, { status: 404 })));
    await expect(getNavigationPreview("footer", "expired")).resolves.toBeNull();
  });

  it("does not disguise a CMS failure as an expired token", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(null, { status: 500 })));
    await expect(getNavigationPreview("navbar", "token")).rejects.toThrow("CMS API returned 500");
  });
});
