import { describe, expect, it } from "vitest";

import { buildRobots } from "./buildRobots";

describe("buildRobots", () => {
  it("allows crawling and points to the sitemap", () => {
    expect(buildRobots("https://casavia.example")).toEqual({
      rules: { userAgent: "*", allow: "/" },
      sitemap: "https://casavia.example/sitemap.xml",
    });
  });
});
