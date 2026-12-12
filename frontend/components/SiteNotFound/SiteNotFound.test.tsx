import type { ReactNode } from "react";
import { render, screen } from "@testing-library/react";
import { expect, it, vi } from "vitest";

import SiteNotFound from "./SiteNotFound";

vi.mock("@/components/SiteFrame/SiteFrame", () => ({ default: ({ children }: { children: ReactNode }) => <main>{children}</main> }));

it("renders the site's 404 content inside the shared page layout", () => {
  render(<SiteNotFound />);

  expect(screen.getByRole("main").textContent).toContain("We couldn't find that page");
});
