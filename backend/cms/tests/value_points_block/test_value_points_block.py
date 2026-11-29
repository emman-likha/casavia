import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import ValuePointsBlock
from cms.tests.conftest import clean_block


def point(n):
    return {"icon": None, "title": f"Point {n}", "text": "Plain-language guidance."}


def raw_points(count):
    return {"heading": "Why Casavia", "intro": "", "items": [point(n) for n in range(count)]}


def test_three_points_are_valid():
    value = clean_block(ValuePointsBlock(), raw_points(3))
    assert [item["title"] for item in value["items"]] == ["Point 0", "Point 1", "Point 2"]


@pytest.mark.parametrize("count", [1, 5])
def test_too_few_or_too_many_points_are_invalid(count):
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(ValuePointsBlock(), raw_points(count))
    assert "items" in exc.value.block_errors


def test_point_text_over_300_chars_is_invalid():
    raw = raw_points(2)
    raw["items"][0]["text"] = "x" * 301
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(ValuePointsBlock(), raw)
    assert "items" in exc.value.block_errors
