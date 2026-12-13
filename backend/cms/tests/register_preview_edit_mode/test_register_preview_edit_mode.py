from django.urls import reverse

from cms.wagtail_hooks import register_preview_edit_mode


def test_preview_edit_mode_is_a_sidebar_switch():
    item = register_preview_edit_mode()

    assert item.label == "Edit mode"
    assert item.attrs == {"data-preview-edit-toggle": "", "role": "switch", "aria-checked": "false"}


def test_wagtail_admin_loads_the_sidebar_switch_and_its_assets(admin_client):
    html = admin_client.get(reverse("wagtailadmin_home")).content.decode()

    assert "data-preview-edit-toggle" in html
    assert "preview-edit-mode.js" in html
    assert "preview-edit-mode.css" in html
