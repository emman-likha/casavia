import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { card } from "@/lib/cms/testFixtures";

import GuideCard from "./GuideCard";

describe("GuideCard", () => {
  it("links the title to the guide and shows intro and date", () => {
    render(<GuideCard guide={card()} />);
    const link = screen.getByRole("link", { name: "Renting in Singapore" });
    expect(link.getAttribute("href")).toBe("/renting-in-singapore");
    expect(screen.getByText("Deposits, agent fees and lease terms.")).toBeTruthy();
    expect(screen.getByText("04 Nov 2026").tagName).toBe("TIME");
  });

  it("shows the category above the title", () => {
    render(<GuideCard guide={card()} />);
    expect(screen.getByText("Renting")).toBeTruthy();
  });

  it("leaves out the category when there is none", () => {
    render(<GuideCard guide={card({ category: null })} />);
    expect(screen.queryByText("Renting")).toBeNull();
  });

  it("uses the given heading level", () => {
    render(<GuideCard guide={card()} headingLevel={2} />);
    expect(screen.getByRole("heading", { level: 2, name: "Renting in Singapore" })).toBeTruthy();
  });

  it("handles a guide without image, intro or date", () => {
    render(<GuideCard guide={card({ image: null, intro: "", updated: null })} />);
    expect(screen.queryByRole("img")).toBeNull();
    expect(screen.queryByText(/Updated/)).toBeNull();
  });
});
