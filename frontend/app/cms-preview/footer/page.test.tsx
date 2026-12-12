import { render, screen } from "@testing-library/react";
import { expect, it, vi } from "vitest";

import FooterPreviewPage, { metadata } from "./page";

vi.mock("@/components/FooterPreview/FooterPreview", () => ({ default: () => <footer>Footer preview</footer> }));

it("mounts the Footer preview and keeps its URL out of search indexes", () => {
  render(<FooterPreviewPage params={Promise.resolve({})} searchParams={Promise.resolve({})} />);

  expect(screen.getByRole("contentinfo").textContent).toBe("Footer preview");
  expect(metadata.robots).toEqual({ index: false, follow: false });
  expect(metadata.referrer).toBe("no-referrer");
});
