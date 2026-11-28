import { fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import GlobalError from "./GlobalError";

const { captureException } = vi.hoisted(() => ({ captureException: vi.fn() }));
vi.mock("@sentry/nextjs", () => ({ captureException }));

describe("GlobalError", () => {
  beforeEach(() => {
    // The component renders <html>/<body>, which React warns about inside the test container.
    vi.spyOn(console, "error").mockImplementation(() => {});
  });

  afterEach(() => {
    vi.restoreAllMocks();
    captureException.mockClear();
  });

  it("shows a friendly error message", () => {
    render(<GlobalError error={new Error("boom")} reset={vi.fn()} />);

    expect(screen.getByRole("heading", { name: "Something went wrong" })).toBeTruthy();
    expect(screen.getByRole("alert")).toBeTruthy();
  });

  it("reports the error to Sentry once", () => {
    const error = Object.assign(new Error("boom"), { digest: "abc123" });

    render(<GlobalError error={error} reset={vi.fn()} />);

    expect(captureException).toHaveBeenCalledTimes(1);
    expect(captureException).toHaveBeenCalledWith(error);
  });

  it("reports again when a different error arrives", () => {
    const { rerender } = render(<GlobalError error={new Error("first")} reset={vi.fn()} />);
    rerender(<GlobalError error={new Error("second")} reset={vi.fn()} />);

    expect(captureException).toHaveBeenCalledTimes(2);
  });

  it("calls reset when the visitor clicks Try again", () => {
    const reset = vi.fn();

    render(<GlobalError error={new Error("boom")} reset={reset} />);
    fireEvent.click(screen.getByRole("button", { name: "Try again" }));

    expect(reset).toHaveBeenCalledTimes(1);
  });

  it("handles an error with no message or digest", () => {
    const error = new Error();

    render(<GlobalError error={error} reset={vi.fn()} />);

    expect(screen.getByRole("heading", { name: "Something went wrong" })).toBeTruthy();
    expect(captureException).toHaveBeenCalledWith(error);
  });
});
