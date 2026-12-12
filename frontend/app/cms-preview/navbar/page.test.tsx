import { render, screen } from "@testing-library/react";
import { expect, it, vi } from "vitest";

import NavbarPreviewPage, { metadata } from "./page";

vi.mock("@/components/NavbarPreview/NavbarPreview", () => ({ default: () => <h1>Navbar preview</h1> }));

it("mounts the Navbar preview and keeps the preview URL out of search indexes", () => {
  render(<NavbarPreviewPage params={Promise.resolve({})} searchParams={Promise.resolve({})} />);

  expect(screen.getByRole("heading", { name: "Navbar preview" })).toBeTruthy();
  expect(metadata.robots).toEqual({ index: false, follow: false });
});
