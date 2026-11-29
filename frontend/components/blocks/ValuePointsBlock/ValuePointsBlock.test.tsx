import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { image } from "@/lib/cms/testFixtures";

import ValuePointsBlock from "./ValuePointsBlock";

const items = [
  { icon: null, title: "Local knowledge", text: "City insight." },
  { icon: { ...image, alt: "" }, title: "Plain language", text: "No jargon." },
  { icon: null, title: "Independent", text: "Honest advice." },
];

describe("ValuePointsBlock", () => {
  it("renders heading, intro and numbered points", () => {
    render(<ValuePointsBlock value={{ heading: "Why Casavia", intro: "Three reasons.", items }} />);
    expect(screen.getByRole("heading", { level: 2, name: "Why Casavia" })).toBeTruthy();
    expect(screen.getByText("Three reasons.")).toBeTruthy();
    expect(screen.getAllByRole("heading", { level: 3 }).map((h) => h.textContent)).toEqual([
      "Local knowledge",
      "Plain language",
      "Independent",
    ]);
    expect(screen.getByText("01")).toBeTruthy();
    expect(screen.getByText("03")).toBeTruthy();
  });

  it("omits an empty intro", () => {
    const { container } = render(<ValuePointsBlock value={{ heading: "Why", intro: "", items }} />);
    expect(container.querySelectorAll("p")).toHaveLength(3);
  });
});
