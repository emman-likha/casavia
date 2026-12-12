import { describe, expect, it } from "vitest";

import { guidesHref } from "./guidesHref";

describe("guidesHref", () => {
  it("adds category and page", () => {
    expect(guidesHref("/guides", { category: "buying", page: 2 })).toBe("/guides?category=buying&page=2");
  });

  it("leaves out page 1 and 'all categories'", () => {
    expect(guidesHref("/guides", { category: "", page: 1 })).toBe("/guides");
    expect(guidesHref("/guides")).toBe("/guides");
  });

  it("keeps a page number without a category", () => {
    expect(guidesHref("/guides", { page: 3 })).toBe("/guides?page=3");
  });

  it("encodes unusual category values", () => {
    expect(guidesHref("/guides", { category: "a&b" })).toBe("/guides?category=a%26b");
  });
});
