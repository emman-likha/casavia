import { describe, expect, it } from "vitest";

import { pathFromSlug } from "./pathFromSlug";

describe("pathFromSlug", () => {
  it("maps no segments to the home page", () => {
    expect(pathFromSlug(undefined)).toBe("/");
    expect(pathFromSlug([])).toBe("/");
  });

  it("joins segments into a path", () => {
    expect(pathFromSlug(["renting"])).toBe("/renting");
    expect(pathFromSlug(["guides", "lisbon"])).toBe("/guides/lisbon");
  });

  it("decodes URL-encoded segments", () => {
    expect(pathFromSlug(["caf%C3%A9"])).toBe("/café");
  });
});
