import { readFileSync } from "node:fs";
import { fireEvent } from "@testing-library/react";
import { expect, it, vi } from "vitest";

it("opens the preview and reveals the correct Wagtail block only for the trusted frame", () => {
  document.body.innerHTML = `
    <aside data-wagtail-sidebar><a href="#" data-preview-edit-toggle role="switch">Edit mode</a></aside>
    <button data-side-panel-toggle="preview" aria-expanded="false">Preview</button>
    <iframe data-w-preview-target="iframe"></iframe>
    <main id="main">
      <div data-contentpath="body">
        <div data-streamfield-child data-contentpath="other-block"></div>
        <div data-streamfield-child data-contentpath="hero-id">
          <section data-panel>
            <div class="w-panel__header"><button data-panel-toggle aria-expanded="false">Expand hero</button></div>
            <div data-contentpath="headline"><input aria-label="Headline"></div>
          </section>
        </div>
      </div>
    </main>`;
  const outer = document.querySelector("iframe")!;
  const frame = outer.contentDocument!.createElement("iframe");
  frame.setAttribute("data-site-preview", "");
  frame.src = "http://preview.example/cms-preview";
  outer.contentDocument!.body.append(frame);
  const sendMode = vi.spyOn(frame.contentWindow!, "postMessage");
  const openPreview = vi.fn();
  const expandBlock = vi.fn();
  const toggle = document.querySelector<HTMLAnchorElement>("[data-preview-edit-toggle]")!;
  const headline = document.querySelector<HTMLInputElement>("[aria-label=Headline]")!;
  const field = headline.parentElement!;
  const row = field.closest("[data-streamfield-child]")!;
  const scrollToField = vi.fn();
  const scrollToRow = vi.fn();
  Object.defineProperty(field, "scrollIntoView", { value: scrollToField });
  Object.defineProperty(row, "scrollIntoView", { value: scrollToRow });
  document.querySelector("[data-side-panel-toggle]")!.addEventListener("click", openPreview);
  document.querySelector("[data-panel-toggle]")!.addEventListener("click", expandBlock);
  const listeners = vi.spyOn(window, "addEventListener");
  const script = readFileSync("../backend/config/static/js/preview-edit-mode.js", "utf8");
  const message = (type: string, path?: string, origin = "http://preview.example") => {
    const event = new MessageEvent("message", { origin, data: { type, path } });
    Object.defineProperty(event, "source", { value: frame.contentWindow });
    window.dispatchEvent(event);
  };

  try {
    window.eval(script);
    message("casavia:preview-ready");
    expect(sendMode).toHaveBeenLastCalledWith({ type: "casavia:preview-mode", enabled: false }, "http://preview.example");

    fireEvent.click(toggle);
    expect(toggle.getAttribute("aria-checked")).toBe("true");
    expect(openPreview).toHaveBeenCalledOnce();
    expect(sendMode).toHaveBeenLastCalledWith({ type: "casavia:preview-mode", enabled: true }, "http://preview.example");

    message("casavia:preview-select", "body.hero-id:0.headline", "http://untrusted.example");
    expect(scrollToField).not.toHaveBeenCalled();

    // The saved ID wins over the displayed position if the editor has reordered blocks.
    message("casavia:preview-select", "body.hero-id:0");
    expect(expandBlock).toHaveBeenCalledOnce();
    expect(scrollToRow).toHaveBeenCalledOnce();

    message("casavia:preview-select", "body.hero-id:0.headline");
    expect(document.activeElement).toBe(headline);
    expect(scrollToField).toHaveBeenCalledOnce();
    expect(field.hasAttribute("data-preview-edit-selected")).toBe(true);

    fireEvent.keyDown(toggle, { key: " " });
    expect(toggle.getAttribute("aria-checked")).toBe("false");
    expect(field.hasAttribute("data-preview-edit-selected")).toBe(false);
  } finally {
    for (const [type, handler] of listeners.mock.calls) {
      if (type === "message") window.removeEventListener(type, handler);
    }
    listeners.mockRestore();
    sessionStorage.removeItem("casavia.previewEditMode");
    document.body.replaceChildren();
  }
});
