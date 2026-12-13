import { fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import PreviewEditMode from "./PreviewEditMode";

afterEach(() => vi.unstubAllGlobals());

describe("PreviewEditMode", () => {
  it("leaves links alone when opened outside the Wagtail preview panel", () => {
    render(<><PreviewEditMode /><a href="#test">Preview link</a></>);

    expect(fireEvent.click(screen.getByText("Preview link"))).toBe(true);
    expect(document.documentElement.hasAttribute("data-preview-edit-mode")).toBe(false);
  });

  it("accepts mode only from the editor and intercepts mapped clicks when enabled", () => {
    const realWindow = window;
    const origin = "http://cms.example";
    const editor = { postMessage: vi.fn() };
    const embeddedWindow = Object.create(realWindow, {
      top: { value: editor },
      parent: { value: {} },
      addEventListener: { value: realWindow.addEventListener.bind(realWindow) },
      removeEventListener: { value: realWindow.removeEventListener.bind(realWindow) },
    });
    vi.stubGlobal("window", embeddedWindow);
    const referrer = vi.spyOn(document, "referrer", "get").mockReturnValue(origin + "/");
    const sendMode = (from: string, enabled: boolean) => {
      const event = new MessageEvent("message", { origin: from, data: { type: "casavia:preview-mode", enabled } });
      Object.defineProperty(event, "source", { value: editor });
      realWindow.dispatchEvent(event);
    };

    try {
      const view = render(
        <>
          <PreviewEditMode />
          <section data-preview-path="body.hero-id:0">
            <a href="#target" data-preview-field="primary_cta"><span>Read more</span></a>
          </section>
          <a href="#unmapped">Unmapped link</a>
        </>,
      );
      expect(editor.postMessage).toHaveBeenCalledWith({ type: "casavia:preview-ready" }, origin);

      sendMode("http://untrusted.example", true);
      expect(fireEvent.click(screen.getByText("Read more"))).toBe(true);

      sendMode(origin, true);
      expect(fireEvent.click(screen.getByText("Read more"))).toBe(false);
      expect(editor.postMessage).toHaveBeenLastCalledWith({
        type: "casavia:preview-select",
        path: "body.hero-id:0.primary_cta",
      }, origin);
      expect(fireEvent.click(screen.getByText("Unmapped link"))).toBe(false);
      expect(editor.postMessage).toHaveBeenCalledTimes(2);

      sendMode(origin, false);
      expect(fireEvent.click(screen.getByText("Read more"))).toBe(true);
      view.unmount();
    } finally {
      referrer.mockRestore();
    }
  });
});
