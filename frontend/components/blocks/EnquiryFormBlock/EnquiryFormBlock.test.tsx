import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import EnquiryFormBlock from "./EnquiryFormBlock";

const value = { heading: "Send us an enquiry", intro: "We reply within a day.", success_message: "Thanks!" };

describe("EnquiryFormBlock", () => {
  it("renders the heading, intro and the fixed form fields", () => {
    render(<EnquiryFormBlock value={value} />);
    expect(screen.getByRole("heading", { level: 2, name: "Send us an enquiry" })).toBeTruthy();
    expect(screen.getByText("We reply within a day.")).toBeTruthy();
    for (const label of ["Name", "Email", "Country code", "Phone", "Message"]) {
      expect(screen.getByLabelText(label)).toBeTruthy();
    }
  });

  it("keeps the submit button disabled until sending is built", () => {
    render(<EnquiryFormBlock value={value} />);
    expect((screen.getByRole("button", { name: "Send enquiry" }) as HTMLButtonElement).disabled).toBe(true);
  });
});
