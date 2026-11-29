import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import NotFound from "./NotFound";

describe("NotFound", () => {
  it("shows a friendly message and a way home", () => {
    render(<NotFound />);
    expect(screen.getByRole("heading", { level: 1, name: "We couldn't find that page" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Go to the home page" }).getAttribute("href")).toBe("/");
  });
});
