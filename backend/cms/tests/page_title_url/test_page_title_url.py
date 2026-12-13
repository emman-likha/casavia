from django.urls import reverse


def test_page_editor_displays_the_nested_url_below_the_title_help_text(admin_client, publish_guide):
    page = publish_guide(title="Renting in Singapore", slug="singapore-rental-guide")

    response = admin_client.get(reverse("wagtailadmin_pages:edit", args=[page.pk]), HTTP_HOST="localhost:8000")

    assert response.status_code == 200
    html = response.content.decode()
    before_url, after_url = html.split("data-page-title-url", 1)
    title_panel = before_url.rsplit("<section", 1)[-1]
    assert 'name="title"' in title_panel
    assert "like it to be seen by the public" in title_panel
    assert "<code>localhost:8000/guides/singapore-rental-guide/</code>" in after_url.split("</section>", 1)[0]


def test_home_page_url_displays_only_the_host(admin_client, home_page):
    response = admin_client.get(reverse("wagtailadmin_pages:edit", args=[home_page.pk]), HTTP_HOST="localhost:8000")

    assert response.status_code == 200
    html = response.content.decode()
    assert "<code>localhost:8000</code>" in html
    assert "localhost:8000/home" not in html


def test_page_title_url_is_specific_to_the_editor(admin_client):
    response = admin_client.get(reverse("wagtailadmin_home"))

    assert response.status_code == 200
    assert "data-page-title-url" not in response.content.decode()
