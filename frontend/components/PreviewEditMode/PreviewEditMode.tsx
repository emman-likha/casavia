"use client";

import { useEffect } from "react";

export default function PreviewEditMode() {
  useEffect(() => {
    // The CMS preview panel embeds a Wagtail wrapper, which in turn embeds this page.
    const editor = window.top;
    if (!editor || editor === window || editor === window.parent || !document.referrer) return;
    const origin = new URL(document.referrer).origin;
    let enabled = false;

    const receiveMode = (event: MessageEvent) => {
      if (event.source !== editor || event.origin !== origin ||
          event.data?.type !== "casavia:preview-mode" || typeof event.data.enabled !== "boolean") return;
      enabled = event.data.enabled;
      document.documentElement.toggleAttribute("data-preview-edit-mode", enabled);
    };

    const selectField = (event: MouseEvent) => {
      if (!enabled || !(event.target instanceof Element)) return;
      // Menus can still be expanded to reach the links they contain.
      if (event.target.closest("summary")) return;
      const mapped = event.target.closest("[data-preview-path]");
      const path = mapped?.getAttribute("data-preview-path");
      const field = event.target.closest("[data-preview-field]");
      const relative = field && mapped?.contains(field) ? field.getAttribute("data-preview-field") : null;
      if (!path && !event.target.closest("a,button,input,select,textarea")) return;
      event.preventDefault();
      event.stopPropagation();
      if (path) editor.postMessage({ type: "casavia:preview-select", path: relative ? `${path}.${relative}` : path }, origin);
    };

    const preventSubmit = (event: SubmitEvent) => {
      if (enabled) {
        event.preventDefault();
        event.stopPropagation();
      }
    };

    window.addEventListener("message", receiveMode);
    document.addEventListener("click", selectField, true);
    document.addEventListener("auxclick", selectField, true);
    document.addEventListener("submit", preventSubmit, true);
    editor.postMessage({ type: "casavia:preview-ready" }, origin);
    return () => {
      window.removeEventListener("message", receiveMode);
      document.removeEventListener("click", selectField, true);
      document.removeEventListener("auxclick", selectField, true);
      document.removeEventListener("submit", preventSubmit, true);
      document.documentElement.removeAttribute("data-preview-edit-mode");
    };
  }, []);

  return null;
}
