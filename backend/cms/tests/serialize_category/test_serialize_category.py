import pytest

from cms.serializers import serialize_category


@pytest.mark.django_db
def test_value_and_label(make_article):
    article = make_article()
    article.category = "investing"
    assert serialize_category(article) == {"value": "investing", "label": "Investing"}


@pytest.mark.django_db
def test_none_without_a_category(make_article):
    assert serialize_category(make_article()) is None


@pytest.mark.django_db
def test_none_for_pages_without_the_field(home_page):
    assert serialize_category(home_page.specific) is None
