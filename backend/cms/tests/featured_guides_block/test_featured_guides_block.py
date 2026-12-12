import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import FeaturedGuidesBlock
from cms.tests.conftest import clean_block


def raw_featured(empty_link, **overrides):
    raw = {
        "heading": "Latest guides",
        "featured_guide": None,
        "mode": "latest",
        "guides": [],
        "count": 6,
        "view_all": empty_link,
    }
    raw.update(overrides)
    return raw


@pytest.mark.django_db
def test_latest_mode_without_guides_is_valid(empty_link):
    value = clean_block(FeaturedGuidesBlock(), raw_featured(empty_link))
    assert value["mode"] == "latest"
    assert value["count"] == 6


@pytest.mark.django_db
def test_manual_mode_without_guides_is_invalid(empty_link):
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(FeaturedGuidesBlock(), raw_featured(empty_link, mode="manual"))
    assert "guides" in exc.value.block_errors


@pytest.mark.django_db
def test_draft_allows_manual_mode_without_guides(empty_link):
    block = FeaturedGuidesBlock()
    value = block.clean_deferred(block.to_python(raw_featured(empty_link, mode="manual")))
    assert value["mode"] == "manual"


@pytest.mark.django_db
def test_manual_mode_with_an_article_is_valid(empty_link, make_article):
    article = make_article()
    raw = raw_featured(empty_link, mode="manual", guides=[article.id])
    value = clean_block(FeaturedGuidesBlock(), raw)
    assert [page.id for page in value["guides"]] == [article.id]


@pytest.mark.django_db
def test_non_article_guide_is_invalid(empty_link, home_page):
    raw = raw_featured(empty_link, mode="manual", guides=[home_page.id])
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(FeaturedGuidesBlock(), raw)
    assert "guides" in exc.value.block_errors


@pytest.mark.django_db
def test_count_over_12_is_invalid(empty_link):
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(FeaturedGuidesBlock(), raw_featured(empty_link, count=13))
    assert "count" in exc.value.block_errors


def test_defaults():
    block = FeaturedGuidesBlock()
    assert block.child_blocks["mode"].get_default() == "latest"
    assert block.child_blocks["count"].get_default() == 6


def test_source_defaults_to_all():
    assert FeaturedGuidesBlock().child_blocks["source"].get_default() == "all"


@pytest.mark.django_db
def test_chosen_source_without_page_is_invalid(empty_link):
    raw = raw_featured(empty_link, source="chosen", source_page=None)
    with pytest.raises(StructBlockValidationError) as err:
        clean_block(FeaturedGuidesBlock(), raw)
    assert "source_page" in err.value.block_errors


@pytest.mark.django_db
def test_chosen_source_with_page_is_valid(empty_link, guides_page):
    value = clean_block(FeaturedGuidesBlock(), raw_featured(empty_link, source="chosen", source_page=guides_page.id))
    assert value["source_page"].id == guides_page.id
