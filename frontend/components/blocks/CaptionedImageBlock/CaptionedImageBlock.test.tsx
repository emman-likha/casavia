import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { image } from "@/lib/cms/testFixtures";

import CaptionedImageBlock from "./CaptionedImageBlock";

describe("CaptionedImageBlock", () => {
  it("renders the image in a figure with its caption", () => {
    render(<CaptionedImageBlock value={{ image, caption: "A courtyard in Sintra" }} />);
    expect(screen.getByRole("img", { name: "Sunlit courtyard" })).toBeTruthy();
    expect(screen.getByText("A courtyard in Sintra").tagName).toBe("FIGCAPTION");
  });

  it("omits an empty caption", () => {
    const { container } = render(<CaptionedImageBlock value={{ image, caption: "" }} />);
    expect(container.querySelector("figcaption")).toBeNull();
  });

  it("renders nothing when the image was deleted", () => {
    const { container } = render(<CaptionedImageBlock value={{ image: null, caption: "Gone" }} />);
    expect(container.innerHTML).toBe("");
  });
});
