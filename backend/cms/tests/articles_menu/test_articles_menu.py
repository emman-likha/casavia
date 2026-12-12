import pytest
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.test import RequestFactory
from django.urls import reverse
from wagtail.models import GroupPagePermission

from cms.wagtail_hooks import ArticlesMenu, article_list_url


def labels_and_urls(user):
    request = RequestFactory().get("/admin/")
    request.user = user
    return [(item.label, item.url) for item in ArticlesMenu().menu_items_for_request(request)]


@pytest.mark.django_db
def test_lists_all_articles_then_each_folder_then_new_folder(admin_user, home_page, guides_page, folder):
    assert labels_and_urls(admin_user) == [
        ("All articles", article_list_url()),
        ("Guides", article_list_url(guides_page)),
        ("Tips", article_list_url(folder)),
        ("New folder", reverse("wagtailadmin_pages:add", args=("cms", "guidesindexpage", home_page.pk))),
    ]


@pytest.mark.django_db
def test_without_folders_still_offers_all_articles_and_new_folder(admin_user):
    assert [label for label, _ in labels_and_urls(admin_user)] == ["All articles", "New folder"]


@pytest.mark.django_db
def test_editor_who_cannot_add_under_home_gets_no_new_folder(home_page, guides_page):
    user = get_user_model().objects.create_user("editor", password="x")
    group = Group.objects.create(name="Guide editors")
    group.permissions.add(Permission.objects.get(codename="access_admin"))
    user.groups.add(group)
    GroupPagePermission.objects.create(
        group=group, page=guides_page, permission=Permission.objects.get(codename="add_page")
    )
    assert [label for label, _ in labels_and_urls(user)] == ["All articles", "Guides"]


@pytest.mark.django_db
def test_sidebar_shows_the_articles_submenu(admin_client, guides_page):
    html = admin_client.get(reverse("wagtailadmin_home")).content.decode()
    assert "All articles" in html
    assert "New folder" in html
    assert article_list_url(guides_page) in html
