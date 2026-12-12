import { afterEach, describe, expect, it, vi } from "vitest";

import { getNavigation } from "./getNavigation";

vi.mock("next/cache", () => ({ cacheLife: vi.fn(), cacheTag: vi.fn() }));

afterEach(() => vi.unstubAllGlobals());

describe("getNavigation", () => {
  it("uses the saved navbar and footer", async () => {
    const data = { navbar: { brand: "Casavia Global" }, footer: { description: "Global property guides" } };
    const fetch = vi.fn().mockResolvedValue(Response.json(data));
    vi.stubGlobal("fetch", fetch);

    expect(await getNavigation()).toEqual(data);
    expect(fetch).toHaveBeenCalledWith(expect.stringMatching(/\/api\/cms\/navigation$/), expect.anything());
  });

  it("keeps basic links available when the CMS request fails", async () => {
    vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new Error("unavailable")));

    expect((await getNavigation()).navbar.links).toEqual([{ label: "Guides", href: "/guides" }]);
  });

  it("uses defaults when the migration endpoint is unavailable or empty", async () => {
    const fetch = vi.fn().mockResolvedValueOnce(new Response(null, { status: 404 })).mockResolvedValueOnce(Response.json(null));
    vi.stubGlobal("fetch", fetch);

    expect((await getNavigation()).navbar.brand).toBe("Casavia");
    expect((await getNavigation()).footer.legal_links).toEqual([]);
  });
});
