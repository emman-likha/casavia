(() => {
    const key = "casavia.previewEditMode";
    const toggleSelector = "[data-preview-edit-toggle]";
    const sidebar = document.querySelector("[data-wagtail-sidebar]");
    if (!sidebar) return;

    let enabled = sessionStorage.getItem(key) === "true";
    let selected;

    const previewFrames = () => Array.from(document.querySelectorAll('[data-w-preview-target="iframe"]'))
        .map((frame) => frame.contentDocument?.querySelector("iframe[data-site-preview]"))
        .filter(Boolean);

    const sendMode = (frame) => {
        frame.contentWindow.postMessage({ type: "casavia:preview-mode", enabled }, new URL(frame.src).origin);
    };

    const reflectMode = () => {
        sidebar.querySelector(toggleSelector)?.setAttribute("aria-checked", String(enabled));
    };

    const revealField = (path) => {
        if (typeof path !== "string" || !/^[a-z_]+(?:\.(?:[a-z0-9_-]+(?::\d+)?))*$/i.test(path)) return;
        const [field, ...parts] = path.split(".");
        let target = document.querySelector(`#main [data-contentpath="${field}"]`);
        if (!target && !parts.length) {
            target = document.getElementById(`id_${field}`)?.closest("[data-panel], [data-field]");
        }
        if (!target) return;

        for (const part of parts) {
            const [name, index] = part.split(":");
            let child = target.querySelector(`[data-contentpath="${name}"]`);
            if (index !== undefined) {
                const rows = Array.from(target.querySelectorAll("[data-streamfield-child]"))
                    .filter((row) => row.parentElement.closest("[data-streamfield-child]") === target.closest("[data-streamfield-child]"))
                    .filter((row) => !row.hidden && !row.querySelector(':scope > input[name$="-deleted"]')?.value);
                child = rows.find((row) => row.dataset.contentpath === name);
                const unsaved = rows[Number(index)];
                if (!child && unsaved && !unsaved.dataset.contentpath) child = unsaved;
                if (!child) return;
            }
            if (!child) break;
            target = child;
        }

        const ancestors = [];
        for (let node = target; node && node.id !== "main"; node = node.parentElement) {
            ancestors.unshift(node);
        }
        const blockPanel = target.querySelector(":scope > [data-panel]");
        if (target.matches("[data-streamfield-child]") && blockPanel) ancestors.push(blockPanel);
        for (const node of ancestors) {
            if (node.matches('[role="tabpanel"][hidden]')) {
                document.querySelector(`[role="tab"][aria-controls="${CSS.escape(node.id)}"]`)?.click();
            }
            if (node.matches("[data-panel]")) {
                node.querySelector(':scope > .w-panel__header [data-panel-toggle][aria-expanded="false"]')?.click();
            }
        }

        selected?.removeAttribute("data-preview-edit-selected");
        selected = target;
        target.setAttribute("data-preview-edit-selected", "");
        const control = parts.at(-1)?.includes(":") ? null :
            target.querySelector('input:not([type="hidden"]):not([disabled]), textarea:not([disabled]), select:not([disabled]), [contenteditable="true"]');
        if (!control) target.setAttribute("tabindex", "-1");
        (control || target).focus({ preventScroll: true });
        target.scrollIntoView({ block: "center" });
    };

    new MutationObserver(reflectMode).observe(sidebar, { childList: true, subtree: true });
    reflectMode();

    sidebar.addEventListener("click", (event) => {
        if (!event.target.closest(toggleSelector)) return;
        event.preventDefault();
        event.stopPropagation();
        enabled = !enabled;
        sessionStorage.setItem(key, String(enabled));
        reflectMode();
        if (enabled) {
            document.querySelector('[data-side-panel-toggle="preview"][aria-expanded="false"]')?.click();
        }
        previewFrames().forEach(sendMode);
        if (!enabled) selected?.removeAttribute("data-preview-edit-selected");
    }, true);

    sidebar.addEventListener("keydown", (event) => {
        if (event.key === " " && event.target.matches(toggleSelector)) {
            event.preventDefault();
            event.target.click();
        }
    });

    window.addEventListener("message", (event) => {
        if (!["casavia:preview-ready", "casavia:preview-select"].includes(event.data?.type)) return;
        const frame = previewFrames().find((item) => item.contentWindow === event.source && new URL(item.src).origin === event.origin);
        if (!frame) return;
        if (event.data.type === "casavia:preview-ready") sendMode(frame);
        if (enabled && event.data.type === "casavia:preview-select") revealField(event.data.path);
    });
})();
