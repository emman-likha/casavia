import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import CmsLink from "./CmsLink";

describe("CmsLink", () => {
  it("renders an internal link with its label", () => {
    render(<CmsLink link={{ label: "Guides", href: "/guides", external: false }} />);
    const link = screen.getByRole("link", { name: "Guides" });
    expect(link.getAttribute("href")).toBe("/guides");
    expect(link.getAttribute("rel")).toBeNull();
  });

  it("marks external links as noopener", () => {
    render(<CmsLink link={{ label: "Partner", href: "https://example.com", external: true }} />);
    const link = screen.getByRole("link", { name: "Partner" });
    expect(link.getAttribute("href")).toBe("https://example.com");
    expect(link.getAttribute("rel")).toBe("noopener");
  });

  it("passes the class name through", () => {
    render(<CmsLink link={{ label: "Go", href: "/", external: false }} className="btn" />);
    expect(screen.getByRole("link", { name: "Go" }).className).toContain("btn");
  });

  it("renders nothing for a missing link", () => {
    const { container } = render(<CmsLink link={null} />);
    expect(container.innerHTML).toBe("");
  });
});
