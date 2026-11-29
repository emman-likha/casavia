import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import RichTextBlock from "./RichTextBlock";

describe("RichTextBlock", () => {
  it("renders the CMS HTML", () => {
    render(<RichTextBlock value={'<h2>Buying</h2><p>See <a href="/renting/">renting</a>.</p>'} />);
    expect(screen.getByRole("heading", { level: 2, name: "Buying" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "renting" }).getAttribute("href")).toBe("/renting/");
  });

  it("renders nothing for empty text", () => {
    const { container } = render(<RichTextBlock value="" />);
    expect(container.innerHTML).toBe("");
  });
});
