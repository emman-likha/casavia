try {
    const toolbarPreference = "wagtail:draftail-toolbar";
    if (localStorage.getItem(toolbarPreference) === null) {
        localStorage.setItem(toolbarPreference, "sticky");
    }
} catch {
    // Wagtail can still use its floating toolbar if browser storage is unavailable.
}
