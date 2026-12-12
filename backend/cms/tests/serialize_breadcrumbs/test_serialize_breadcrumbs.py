import pytest

from cms.serializers import serialize_breadcrumbs


@pytest.mark.django_db
def test_guide_ends_with_its_category(publish_guide):
    article = publish_guide("How to buy abroad", category="buying")
    assert serialize_breadcrumbs(article) == [
        {"title": "Home", "path": "/"},
        {"title": "Guides", "path": "/guides"},
        {"title": "Buying", "path": "/guides?category=buying"},
    ]


@pytest.mark.django_db
def test_guide_without_category_ends_with_its_title(publish_guide):
    article = publish_guide("Mortgage basics")
    assert serialize_breadcrumbs(article)[-1] == {"title": "Mortgage basics", "path": "/guides/mortgage-basics"}


@pytest.mark.django_db
def test_category_is_ignored_outside_the_guides_page(publish_article):
    article = publish_article("Loose article", category="buying")
    assert serialize_breadcrumbs(article) == [
        {"title": "Home", "path": "/"},
        {"title": "Loose article", "path": "/loose-article"},
    ]


@pytest.mark.django_db
def test_guides_page_and_home(guides_page, home_page):
    assert serialize_breadcrumbs(guides_page) == [{"title": "Home", "path": "/"}, {"title": "Guides", "path": "/guides"}]
    assert serialize_breadcrumbs(home_page.specific) == [{"title": "Home", "path": "/"}]


@pytest.mark.django_db
def test_folder_is_in_the_trail(publish_in_folder):
    article = publish_in_folder("Tip one", slug="tip-one")
    assert [crumb["title"] for crumb in serialize_breadcrumbs(article)] == ["Home", "Tips", "Tip one"]


@pytest.mark.django_db
def test_folder_article_ends_with_its_category(publish_in_folder):
    article = publish_in_folder("Tip one", slug="tip-one", category="buying")
    crumbs = serialize_breadcrumbs(article)
    assert crumbs[-1] == {"title": "Buying", "path": "/tips?category=buying"}
