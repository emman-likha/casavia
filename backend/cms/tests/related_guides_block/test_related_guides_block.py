import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import RelatedGuidesBlock
from cms.tests.conftest import clean_block


def raw_related(ids):
    return {"heading": "Related guides", "guides": ids}


@pytest.mark.django_db
@pytest.mark.parametrize("count", [1, 3])
def test_one_to_three_guides_are_valid(make_article, count):
    ids = [make_article(f"Guide {n}").id for n in range(count)]
    value = clean_block(RelatedGuidesBlock(), raw_related(ids))
    assert [page.id for page in value["guides"]] == ids


@pytest.mark.django_db
@pytest.mark.parametrize("count", [0, 4])
def test_zero_or_four_guides_are_invalid(make_article, count):
    ids = [make_article(f"Guide {n}").id for n in range(count)]
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(RelatedGuidesBlock(), raw_related(ids))
    assert "guides" in exc.value.block_errors


def test_heading_default():
    assert RelatedGuidesBlock().child_blocks["heading"].get_default() == "Related guides"
