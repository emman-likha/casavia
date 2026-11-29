import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { image } from "@/lib/cms/testFixtures";
import type { HeroValue } from "@/lib/cms/types";

import HeroBlock from "./HeroBlock";

const hero: HeroValue = {
  eyebrow: "Property, explained properly",
  image,
  headline: "Find a place to call home,",
  headline_emphasis: "wherever the world takes you.",
  value_proposition: "Clear, independent guides.",
  primary_cta: { label: "Explore guides", href: "/guides", external: false },
  secondary_cta: { label: "Destinations", href: "/destinations", external: false },
};

describe("HeroBlock", () => {
  it("renders the headline and its emphasis in one H1", () => {
    render(<HeroBlock value={hero} headingLevel={1} />);
    const heading = screen.getByRole("heading", { level: 1 });
    expect(heading.textContent).toBe("Find a place to call home, wherever the world takes you.");
    expect(heading.querySelector("em")?.textContent).toBe("wherever the world takes you.");
  });

  it("renders eyebrow, value proposition, both buttons and the image", () => {
    render(<HeroBlock value={hero} headingLevel={1} />);
    expect(screen.getByText("Property, explained properly")).toBeTruthy();
    expect(screen.getByText("Clear, independent guides.")).toBeTruthy();
    expect(screen.getByRole("link", { name: "Explore guides" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Destinations" })).toBeTruthy();
    expect(screen.getByRole("img", { name: "Sunlit courtyard" })).toBeTruthy();
  });

  it("uses an H2 when the page already has an H1", () => {
    render(<HeroBlock value={hero} headingLevel={2} />);
    expect(screen.getByRole("heading", { level: 2 })).toBeTruthy();
    expect(screen.queryByRole("heading", { level: 1 })).toBeNull();
  });

  it("skips empty optional parts", () => {
    render(
      <HeroBlock
        value={{ ...hero, eyebrow: "", headline_emphasis: "", value_proposition: "", secondary_cta: null }}
        headingLevel={1}
      />,
    );
    expect(screen.getByRole("heading", { level: 1 }).textContent).toBe("Find a place to call home,");
    expect(screen.getAllByRole("link")).toHaveLength(1);
  });
});
