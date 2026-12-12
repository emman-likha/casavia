import pytest

from cms.models import ArticlePage
from cms.serializers import WORDS_PER_MINUTE, reading_minutes


def _article(intro="", body=()):
    return ArticlePage(title="Guide", intro=intro, body=list(body))


def test_counts_rich_text_without_tags_plus_intro_and_quotes():
    words = " ".join(["word"] * WORDS_PER_MINUTE)
    page = _article(
        intro=words,
        body=[
            ("rich_text", f"<h2>{words}</h2><p><b>{words}</b></p>"),
            ("quote", {"quote": words, "attribution": "Someone"}),
        ],
    )
    assert reading_minutes(page) == 4


def test_ignores_non_text_blocks():
    page = _article(body=[("related_guides", {"heading": "Related guides", "guides": []})])
    assert reading_minutes(page) == 1


def test_never_below_one_minute():
    assert reading_minutes(_article()) == 1


@pytest.mark.django_db
def test_works_for_pages_without_intro_or_body(home_page):
    assert reading_minutes(home_page.specific) == 1
