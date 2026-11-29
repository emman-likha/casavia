import pytest

from cms.models import ArticlePage
from cms.tests.page_blocks.test_page_blocks import BLOCK_NAMES


@pytest.mark.django_db
def test_article_with_empty_body_saves_and_publishes(home_page):
    article = ArticlePage(title="Empty body", body=[])
    home_page.add_child(instance=article)
    article.save_revision().publish()
    article.refresh_from_db()
    assert article.live
    assert len(article.body) == 0


@pytest.mark.django_db
def test_article_body_stores_blocks(home_page):
    article = ArticlePage(
        title="Buying abroad",
        body=[
            ("quote", {"quote": "Location matters.", "attribution": ""}),
            ("rich_text", "<h2>Buying</h2>"),
        ],
    )
    home_page.add_child(instance=article)
    article.refresh_from_db()
    assert [block.block_type for block in article.body] == ["quote", "rich_text"]
    assert article.body[0].value["quote"] == "Location matters."


def test_draft_body_with_half_filled_hero_is_allowed():
    # Reviewer scenario: editor adds a Hero, types only the headline, presses "Save draft".
    stream_block = ArticlePage._meta.get_field("body").stream_block
    hero = {
        "eyebrow": "",
        "image": None,
        "headline": "Find a place to call home,",
        "headline_emphasis": "",
        "value_proposition": "",
        "primary_cta": {"label": "", "page": None, "url": ""},
        "secondary_cta": {"label": "", "page": None, "url": ""},
    }
    value = stream_block.clean_deferred(stream_block.to_python([{"type": "hero", "value": hero}]))
    assert value[0].value["headline"] == "Find a place to call home,"


def test_article_body_offers_every_page_block():
    stream_block = ArticlePage._meta.get_field("body").stream_block
    assert list(stream_block.child_blocks) == BLOCK_NAMES


@pytest.mark.django_db
def test_preview_panel_shows_the_frontend_preview_page(publish_article, preview_token):
    _, _, src = preview_token(publish_article("Renting"))
    assert "/cms-preview?content_type=cms.articlepage&token=" in src
