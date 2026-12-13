from django.templatetags.static import static
from django.urls import reverse

from cms.wagtail_hooks import insert_rich_text_toolbar_defaults


def test_toolbar_defaults_load_in_the_page_editor(admin_client, home_page):
    editor = admin_client.get(reverse("wagtailadmin_pages:edit", args=[home_page.pk]))

    assert editor.status_code == 200
    assert insert_rich_text_toolbar_defaults() in editor.content.decode()


def test_toolbar_defaults_are_not_loaded_on_the_admin_dashboard(admin_client):
    dashboard = admin_client.get(reverse("wagtailadmin_home"))

    assert dashboard.status_code == 200
    assert static("js/rich-text-toolbar.js") not in dashboard.content.decode()
