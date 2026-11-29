import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import ValuePointBlock
from cms.tests.conftest import clean_block


def test_point_without_icon_is_valid():
    raw = {"icon": None, "title": "Local knowledge, global view", "text": "City insight."}
    value = clean_block(ValuePointBlock(), raw)
    assert value["title"] == "Local knowledge, global view"
    assert value["icon"] is None


def test_missing_title_is_invalid():
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(ValuePointBlock(), {"icon": None, "title": "", "text": "City insight."})
    assert "title" in exc.value.block_errors


def test_text_over_300_chars_is_invalid():
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(ValuePointBlock(), {"icon": None, "title": "Point", "text": "x" * 301})
    assert "text" in exc.value.block_errors
