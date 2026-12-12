import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import LocaleSelector from "./LocaleSelector";

describe("LocaleSelector", () => {
  it("opens a list containing configured destinations", () => {
    const { container } = render(<LocaleSelector label="EN · International" links={[{ label: "Français", href: "/fr" }]} />);
    fireEvent.click(screen.getByLabelText("Language and region: EN · International"));

    expect(container.querySelector("details")?.open).toBe(true);
    expect(screen.getByRole("link", { name: "Français" }).getAttribute("href")).toBe("/fr");
  });

  it("identifies the current locale when there are no alternatives", () => {
    const { container } = render(<LocaleSelector label="EN · International" links={[]} />);

    expect(container.querySelector('[aria-current="true"]')?.textContent).toBe("EN · International");
    expect(container.querySelectorAll("a")).toHaveLength(0);
  });
});
