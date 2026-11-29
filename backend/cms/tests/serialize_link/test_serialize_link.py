import pytest

from cms.blocks import LinkBlock
from cms.serializers import serialize_link


def link_value(raw):
    return LinkBlock().to_python(raw)


def test_url_link():
    value = link_value({"label": "Guides", "page": None, "url": "https://example.com/g"})
    assert serialize_link(value) == {"label": "Guides", "href": "https://example.com/g", "external": True}


@pytest.mark.django_db
def test_page_link_uses_frontend_path(make_article):
    article = make_article("Selling your home")
    value = link_value({"label": "Read", "page": article.id, "url": ""})
    assert serialize_link(value) == {"label": "Read", "href": "/selling-your-home", "external": False}


def test_empty_link_is_none():
    assert serialize_link(link_value({"label": "", "page": None, "url": ""})) is None


@pytest.mark.django_db
def test_link_to_deleted_page_is_none(make_article):
    article = make_article()
    value = link_value({"label": "Read", "page": article.id, "url": ""})
    article.delete()
    value = link_value({"label": "Read", "page": article.id, "url": ""})
    assert serialize_link(value) is None
