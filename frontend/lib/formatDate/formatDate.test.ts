import { describe, expect, it } from "vitest";

import { formatDate } from "./formatDate";

describe("formatDate", () => {
  it("formats ISO dates the way the design shows them", () => {
    expect(formatDate("2026-03-12T09:30:00+00:00")).toBe("12 Mar 2026");
  });

  it("returns an empty string for missing or invalid dates", () => {
    expect(formatDate(null)).toBe("");
    expect(formatDate("not a date")).toBe("");
  });
});
