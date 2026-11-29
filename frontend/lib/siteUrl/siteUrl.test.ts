import { afterEach, describe, expect, it, vi } from "vitest";

import { siteUrl } from "./siteUrl";

describe("siteUrl", () => {
  afterEach(() => {
    vi.unstubAllEnvs();
  });

  it("uses NEXT_PUBLIC_SITE_URL without a trailing slash", () => {
    vi.stubEnv("NEXT_PUBLIC_SITE_URL", "https://casavia.example/");
    expect(siteUrl()).toBe("https://casavia.example");
  });

  it("defaults to the local frontend", () => {
    vi.stubEnv("NEXT_PUBLIC_SITE_URL", "");
    expect(siteUrl()).toBe("http://localhost:3000");
  });
});
