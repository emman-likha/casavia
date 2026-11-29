import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import type { CmsEmbed } from "@/lib/cms/types";

import VideoBlock from "./VideoBlock";

const embed: CmsEmbed = {
  url: "https://www.youtube.com/watch?v=abc",
  html: '<iframe title="Tour" src="https://www.youtube.com/embed/abc"></iframe>',
  width: 640,
  height: 360,
  title: "Tour",
};

describe("VideoBlock", () => {
  it("renders the provider's embed and the caption", () => {
    const { container } = render(<VideoBlock value={{ video: embed, caption: "A walk-through" }} />);
    expect(container.querySelector("iframe")?.getAttribute("src")).toBe("https://www.youtube.com/embed/abc");
    expect(screen.getByText("A walk-through")).toBeTruthy();
  });

  it("falls back to a link when the embed couldn't be fetched", () => {
    render(<VideoBlock value={{ video: { ...embed, html: null, title: "" }, caption: "" }} />);
    expect(screen.getByRole("link", { name: "Watch the video" }).getAttribute("href")).toBe(embed.url);
  });

  it("renders nothing without a video", () => {
    const { container } = render(<VideoBlock value={{ video: null, caption: "" }} />);
    expect(container.innerHTML).toBe("");
  });
});
