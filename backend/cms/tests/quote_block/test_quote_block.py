import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import QuoteBlock


def clean(raw):
    block = QuoteBlock()
    return block.clean(block.to_python(raw))


def test_quote_without_attribution_is_valid():
    value = clean({"quote": "Location matters.", "attribution": ""})
    assert value["quote"] == "Location matters."
    assert value["attribution"] == ""


def test_empty_quote_is_invalid():
    with pytest.raises(StructBlockValidationError) as exc:
        clean({"quote": "", "attribution": "A buyer"})
    assert "quote" in exc.value.block_errors
