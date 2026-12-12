import pytest
from django.urls import reverse

from cms.wagtail_hooks import article_list_url


@pytest.mark.django_db
def test_without_folder_links_to_all_articles():
    assert article_list_url() == reverse("articles:index")


@pytest.mark.django_db
def test_with_folder_filters_by_parent(folder):
    assert article_list_url(folder) == f"{reverse('articles:index')}?parent={folder.pk}"


@pytest.mark.django_db
def test_none_folder_links_to_all_articles():
    assert article_list_url(None) == reverse("articles:index")
