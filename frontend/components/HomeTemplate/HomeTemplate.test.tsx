import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { image, page } from "@/lib/cms/testFixtures";

import HomeTemplate from "./HomeTemplate";

describe("HomeTemplate", () => {
  it("lets the first hero be the page's H1", () => {
    const home = page({
      type: "home",
      title: "Home",
      body: [
        {
          type: "hero",
          id: "h",
          value: {
            eyebrow: "",
            image,
            headline: "Find a place to call home",
            headline_emphasis: "",
            value_proposition: "",
            primary_cta: null,
            secondary_cta: null,
          },
        },
      ],
    });
    render(<HomeTemplate page={home} />);
    expect(screen.getAllByRole("heading", { level: 1 }).map((h) => h.textContent)).toEqual([
      "Find a place to call home",
    ]);
  });

  it("adds a visually hidden H1 when the body has no hero", () => {
    render(<HomeTemplate page={page({ type: "home", title: "Casavia", body: [] })} />);
    const h1 = screen.getByRole("heading", { level: 1, name: "Casavia" });
    expect(h1.className).toContain("sr-only");
  });
});
