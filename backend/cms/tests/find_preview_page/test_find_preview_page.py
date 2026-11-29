from unittest.mock import patch

import pytest

from cms.models import ArticlePage
from cms.queries import PREVIEW_MAX_AGE, find_preview_page
from home.models import HomePage


@pytest.mark.django_db
def test_returns_the_unsaved_draft(publish_article, preview_token):
    article = publish_article("Renting")
    article.title = "Renting (draft)"
    article.body = [("quote", {"quote": "Unsaved change.", "attribution": ""})]
    content_type, token, _ = preview_token(article)

    page = find_preview_page(content_type, token)

    assert isinstance(page, ArticlePage)
    assert page.id == article.id
    assert page.title == "Renting (draft)"
    assert page.body[0].value["quote"] == "Unsaved change."
    # The published page itself is untouched.
    assert ArticlePage.objects.get(id=article.id).title == "Renting"


@pytest.mark.django_db
def test_works_for_the_home_page(home_page, preview_token):
    home = home_page.specific
    home.body = [("quote", {"quote": "Home draft.", "attribution": ""})]
    content_type, token, _ = preview_token(home)
    page = find_preview_page(content_type, token)
    assert isinstance(page, HomePage)
    assert page.body[0].value["quote"] == "Home draft."


@pytest.mark.django_db
def test_works_for_a_page_that_was_never_saved(home_page, preview_token):
    draft = ArticlePage(title="Brand new")
    draft.set_url_path(home_page)
    draft.depth = home_page.depth + 1
    draft.path = home_page.path + "9999"
    with patch.object(ArticlePage, "get_parent", return_value=home_page):
        content_type, token, _ = preview_token(draft)
    assert find_preview_page(content_type, token).title == "Brand new"


@pytest.mark.django_db
def test_tampered_token_is_rejected(publish_article, preview_token):
    content_type, token, _ = preview_token(publish_article("Renting"))
    assert find_preview_page(content_type, token + "x") is None


@pytest.mark.django_db
def test_expired_token_is_rejected(publish_article, preview_token):
    content_type, token, _ = preview_token(publish_article("Renting"))
    with patch("django.core.signing.time.time", return_value=__import__("time").time() + PREVIEW_MAX_AGE + 5):
        assert find_preview_page(content_type, token) is None


@pytest.mark.django_db
def test_token_for_another_page_type_is_rejected(publish_article, preview_token):
    _, token, _ = preview_token(publish_article("Renting"))
    assert find_preview_page("home.homepage", token) is None


@pytest.mark.django_db
@pytest.mark.parametrize("content_type", ["nope", "nope.nope", "wagtailcore.page", "auth.user"])
def test_unknown_or_non_previewable_content_types_are_rejected(publish_article, preview_token, content_type):
    _, token, _ = preview_token(publish_article("Renting"))
    assert find_preview_page(content_type, token) is None
