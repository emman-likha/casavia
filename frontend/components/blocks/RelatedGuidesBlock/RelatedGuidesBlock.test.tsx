import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { card } from "@/lib/cms/testFixtures";

import RelatedGuidesBlock from "./RelatedGuidesBlock";

describe("RelatedGuidesBlock", () => {
  it("renders the heading and a card per guide", () => {
    const guides = [card({ id: 1, title: "One", path: "/one" }), card({ id: 2, title: "Two", path: "/two" })];
    render(<RelatedGuidesBlock value={{ heading: "Related guides", guides }} />);
    expect(screen.getByRole("heading", { level: 2, name: "Related guides" })).toBeTruthy();
    expect(screen.getAllByRole("article")).toHaveLength(2);
  });

  it("renders nothing when every guide was unpublished", () => {
    const { container } = render(<RelatedGuidesBlock value={{ heading: "Related guides", guides: [] }} />);
    expect(container.innerHTML).toBe("");
  });
});
