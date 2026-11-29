import pytest

from cms.serializers import page_type


@pytest.mark.django_db
def test_home_page_type(home_page):
    assert page_type(home_page) == "home"


@pytest.mark.django_db
def test_article_page_type(make_article):
    assert page_type(make_article()) == "article"


@pytest.mark.django_db
def test_generic_page_is_resolved_to_its_specific_type(make_article):
    article = make_article()
    from wagtail.models import Page

    assert page_type(Page.objects.get(id=article.id)) == "article"
