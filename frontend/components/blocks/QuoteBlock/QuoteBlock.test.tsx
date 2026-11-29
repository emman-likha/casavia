import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import QuoteBlock from "./QuoteBlock";

describe("QuoteBlock", () => {
  it("renders the quote and attribution", () => {
    const { container } = render(<QuoteBlock value={{ quote: "Location matters.", attribution: "A buyer" }} />);
    expect(container.querySelector("blockquote")?.textContent).toContain("Location matters.");
    expect(screen.getByText("A buyer").tagName).toBe("CITE");
  });

  it("omits an empty attribution", () => {
    const { container } = render(<QuoteBlock value={{ quote: "Location matters.", attribution: "" }} />);
    expect(container.querySelector("cite")).toBeNull();
  });
});
