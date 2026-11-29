import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { image } from "@/lib/cms/testFixtures";
import type { BodyBlock } from "@/lib/cms/types";

import StreamField from "./StreamField";

const hero = (id: string, headline: string): BodyBlock => ({
  type: "hero",
  id,
  value: {
    eyebrow: "",
    image,
    headline,
    headline_emphasis: "",
    value_proposition: "",
    primary_cta: null,
    secondary_cta: null,
  },
});

describe("StreamField", () => {
  it("renders blocks in order", () => {
    const { container } = render(
      <StreamField
        blocks={[
          { type: "quote", id: "a", value: { quote: "First", attribution: "" } },
          { type: "rich_text", id: "b", value: "<p>Second</p>" },
        ]}
      />,
    );
    expect(container.textContent).toMatch(/First.*Second/);
  });

  it("gives only the first hero the H1 when asked", () => {
    render(<StreamField blocks={[hero("a", "Main"), hero("b", "Other")]} firstHeroIsH1 />);
    expect(screen.getByRole("heading", { level: 1 }).textContent).toBe("Main");
    expect(screen.getByRole("heading", { level: 2 }).textContent).toBe("Other");
  });

  it("uses H2 heroes by default", () => {
    render(<StreamField blocks={[hero("a", "Main")]} />);
    expect(screen.queryByRole("heading", { level: 1 })).toBeNull();
  });

  it("skips block types it doesn't know yet", () => {
    const unknown = { type: "carousel", id: "x", value: {} } as unknown as BodyBlock;
    const { container } = render(<StreamField blocks={[unknown]} />);
    expect(container.textContent).toBe("");
  });
});
