from django.urls import resolve, reverse

from cms.wagtail_hooks import ExplorerPagesAPIViewSet


def test_registers_explorer_view_on_existing_pages_endpoint():
    endpoint = resolve(reverse("wagtailadmin_api:pages:listing"))

    assert endpoint.func.cls is ExplorerPagesAPIViewSet
