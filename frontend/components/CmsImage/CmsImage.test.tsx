import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { image } from "@/lib/cms/testFixtures";

import CmsImage from "./CmsImage";

describe("CmsImage", () => {
  it("renders the rendition with its alt text and size", () => {
    render(<CmsImage image={image} />);
    const img = screen.getByRole("img", { name: "Sunlit courtyard" });
    expect(img.getAttribute("src")).toBe(image.url);
    expect(img.getAttribute("width")).toBe("1600");
    expect(img.getAttribute("height")).toBe("900");
  });

  it("keeps an empty alt for decorative images", () => {
    const { container } = render(<CmsImage image={{ ...image, alt: "" }} />);
    expect(container.querySelector("img")?.getAttribute("alt")).toBe("");
  });

  it("renders nothing without an image", () => {
    const { container } = render(<CmsImage image={null} />);
    expect(container.innerHTML).toBe("");
  });
});
