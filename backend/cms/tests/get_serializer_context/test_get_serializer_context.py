import pytest
from django.urls import reverse
from wagtail.models import Page


@pytest.mark.django_db
@pytest.mark.parametrize("has_plain_child", [False, True])
def test_explorer_counts_only_visible_children(admin_client, home_page, guides_page, has_plain_child):
    if has_plain_child:
        home_page.add_child(instance=Page(title="About us", slug="about"))

    response = admin_client.get(
        reverse("wagtailadmin_api:pages:listing"), {"child_of": home_page.get_parent().pk, "for_explorer": 1}
    )

    assert response.status_code == 200
    home = next(item for item in response.json()["items"] if item["id"] == home_page.pk)
    assert home["meta"]["children"]["count"] == int(has_plain_child)
