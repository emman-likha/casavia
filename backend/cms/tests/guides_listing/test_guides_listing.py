import pytest

from cms.queries import guides_listing


@pytest.mark.django_db
def test_lists_guides_newest_first_with_the_total(guides_page, publish_guide):
    older = publish_guide("Older", category="buying")
    newer = publish_guide("Newer", category="renting")

    articles, total = guides_listing(guides_page)

    assert [a.id for a in articles] == [newer.id, older.id]
    assert total == 2


@pytest.mark.django_db
def test_filters_by_category(guides_page, publish_guide):
    publish_guide("Buy", category="buying")
    rent = publish_guide("Rent", category="renting")

    articles, total = guides_listing(guides_page, category="renting")

    assert [a.id for a in articles] == [rent.id]
    assert total == 1


@pytest.mark.django_db
def test_paginates(guides_page, publish_guide):
    for n in range(3):
        publish_guide(f"Guide {n}")

    first, total = guides_listing(guides_page, page=1, per_page=2)
    second, _ = guides_listing(guides_page, page=2, per_page=2)

    assert total == 3
    assert len(first) == 2
    assert [a.title for a in second] == ["Guide 0"]


@pytest.mark.django_db
def test_skips_drafts_and_articles_outside_the_listing(guides_page, publish_guide, publish_article):
    publish_guide("Shown")
    publish_article("Under home, not guides")
    draft = publish_guide("Draft")
    draft.unpublish()

    articles, total = guides_listing(guides_page)

    assert [a.title for a in articles] == ["Shown"]
    assert total == 1


@pytest.mark.django_db
def test_empty_listing_has_an_empty_first_page(guides_page):
    assert guides_listing(guides_page) == ([], 0)


@pytest.mark.django_db
@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"category": "castles"}, "Unknown category"),
        ({"page": 0}, "start at 1"),
        ({"page": 2}, "past the end"),
    ],
)
def test_rejects_bad_input(guides_page, kwargs, message):
    with pytest.raises(ValueError, match=message):
        guides_listing(guides_page, **kwargs)


@pytest.mark.django_db
def test_excludes_articles_of_other_parents(guides_page, publish_guide, publish_article):
    publish_guide("In guides")
    publish_article("Under home")

    articles, total = guides_listing(guides_page)

    assert [a.title for a in articles] == ["In guides"]
    assert total == 1
