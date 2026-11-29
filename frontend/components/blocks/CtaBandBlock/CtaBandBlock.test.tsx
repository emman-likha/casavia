import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import type { CtaBandValue } from "@/lib/cms/types";

import CtaBandBlock from "./CtaBandBlock";

const enquiry: CtaBandValue = {
  variant: "enquiry",
  eyebrow: "Talk to us",
  heading: "Thinking about your next move?",
  text: "Tell us where you're headed.",
  button_label: "Get in touch",
  button_link: { label: "Contact", href: "/contact", external: false },
  note: "Prefer email?",
  note_link: { label: "Send us an enquiry", href: "/contact", external: false },
};

describe("CtaBandBlock", () => {
  it("renders an enquiry band with the button label linking to the button link", () => {
    render(<CtaBandBlock value={enquiry} />);
    expect(screen.getByText("Talk to us")).toBeTruthy();
    expect(screen.getByRole("heading", { level: 2, name: "Thinking about your next move?" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Get in touch" }).getAttribute("href")).toBe("/contact");
    expect(screen.getByText(/Prefer email\?/)).toBeTruthy();
    expect(screen.getByRole("link", { name: "Send us an enquiry" })).toBeTruthy();
  });

  it("renders a newsletter band with an email field and the button label", () => {
    render(<CtaBandBlock value={{ ...enquiry, variant: "newsletter", button_label: "Get the guide digest", button_link: null }} />);
    expect(screen.getByLabelText("Email address")).toBeTruthy();
    expect(screen.getByRole("button", { name: "Get the guide digest" })).toBeTruthy();
  });

  it("skips empty optional parts", () => {
    render(<CtaBandBlock value={{ ...enquiry, eyebrow: "", text: "", note: "", note_link: null }} />);
    expect(screen.queryByText("Talk to us")).toBeNull();
    expect(screen.getAllByRole("link")).toHaveLength(1);
  });
});
