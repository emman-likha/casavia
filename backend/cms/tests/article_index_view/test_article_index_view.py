import pytest
from django.urls import reverse

from cms.wagtail_hooks import article_list_url


@pytest.mark.django_db
def test_folder_shows_only_its_articles(admin_client, folder, publish_in_folder, publish_guide):
    publish_in_folder("Tip one")
    publish_guide("Guide one")
    html = admin_client.get(article_list_url(folder)).content.decode()
    assert "Tip one" in html
    assert "Guide one" not in html


@pytest.mark.django_db
def test_folder_name_in_header_and_breadcrumbs(admin_client, folder, publish_in_folder):
    publish_in_folder("Tip one")
    html = admin_client.get(article_list_url(folder)).content.decode()
    assert "Articles: Tips" in html
    assert f'href="{reverse("articles:index")}"' in html  # breadcrumb back to all articles


@pytest.mark.django_db
def test_add_button_creates_article_inside_folder(admin_client, folder, publish_in_folder):
    publish_in_folder("Tip one")
    html = admin_client.get(article_list_url(folder)).content.decode()
    assert reverse("wagtailadmin_pages:add", args=("cms", "articlepage", folder.pk)) in html


@pytest.mark.django_db
def test_without_folder_shows_all_articles(admin_client, publish_in_folder, publish_guide):
    publish_in_folder("Tip one")
    publish_guide("Guide one")
    html = admin_client.get(article_list_url()).content.decode()
    assert "Tip one" in html and "Guide one" in html
    assert "All articles" in html
    assert reverse("articles:choose_parent") in html


@pytest.mark.django_db
def test_unknown_folder_id_does_not_crash(admin_client, publish_guide):
    publish_guide("Guide one")
    response = admin_client.get(reverse("articles:index"), {"parent": 999999})
    assert response.status_code == 200
    assert "All articles" in response.content.decode()


@pytest.mark.django_db
def test_folder_has_edit_folder_button(admin_client, folder):
    html = admin_client.get(article_list_url(folder)).content.decode()
    assert "Edit folder" in html
    assert reverse("wagtailadmin_pages:edit", args=(folder.pk,)) in html


@pytest.mark.django_db
def test_empty_folder_lists_no_articles(admin_client, folder):
    response = admin_client.get(article_list_url(folder))
    assert response.status_code == 200
    assert "Edit folder" in response.content.decode()


@pytest.mark.django_db
def test_all_articles_has_no_edit_folder_button(admin_client, guides_page):
    assert "Edit folder" not in admin_client.get(article_list_url()).content.decode()
