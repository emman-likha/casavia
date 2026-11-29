import pytest
from wagtail.blocks import StructBlockValidationError
from wagtail.models import Page

from cms.blocks import LinkBlock


def clean(block, raw):
    return block.clean(block.to_python(raw))


def test_url_only_is_valid():
    block = LinkBlock()
    value = clean(block, {"label": "Guides", "page": None, "url": "https://example.com"})
    assert value["url"] == "https://example.com"


@pytest.mark.django_db
def test_page_only_is_valid():
    page = Page.objects.get(depth=2)
    block = LinkBlock()
    value = clean(block, {"label": "Home", "page": page.id, "url": ""})
    assert value["page"].id == page.id


def test_neither_page_nor_url_is_invalid():
    block = LinkBlock()
    with pytest.raises(StructBlockValidationError) as exc:
        clean(block, {"label": "Guides", "page": None, "url": ""})
    assert set(exc.value.block_errors) == {"page", "url"}


@pytest.mark.django_db
def test_both_page_and_url_is_invalid():
    page = Page.objects.get(depth=2)
    block = LinkBlock()
    with pytest.raises(StructBlockValidationError) as exc:
        clean(block, {"label": "Home", "page": page.id, "url": "https://example.com"})
    assert set(exc.value.block_errors) == {"page", "url"}


def test_neither_error_message_asks_for_a_target():
    block = LinkBlock()
    with pytest.raises(StructBlockValidationError) as exc:
        clean(block, {"label": "Guides", "page": None, "url": ""})
    assert exc.value.block_errors["url"].messages == ["Choose a page or enter a URL."]


@pytest.mark.django_db
def test_both_error_message_says_not_both():
    page = Page.objects.get(depth=2)
    block = LinkBlock()
    with pytest.raises(StructBlockValidationError) as exc:
        clean(block, {"label": "Home", "page": page.id, "url": "https://example.com"})
    assert exc.value.block_errors["url"].messages == ["Choose a page or enter a URL, not both."]


def test_draft_allows_required_link_without_target():
    # "Save draft" defers required-field checks; a missing target must not block it.
    block = LinkBlock()
    value = block.clean_deferred(block.to_python({"label": "", "page": None, "url": ""}))
    assert value["url"] == ""


@pytest.mark.django_db
def test_draft_still_rejects_page_and_url():
    page = Page.objects.get(depth=2)
    block = LinkBlock()
    raw = {"label": "Home", "page": page.id, "url": "https://example.com"}
    with pytest.raises(StructBlockValidationError) as exc:
        block.clean_deferred(block.to_python(raw))
    assert set(exc.value.block_errors) == {"page", "url"}


def test_optional_empty_link_is_valid():
    block = LinkBlock(required=False)
    value = clean(block, {"label": "", "page": None, "url": ""})
    assert value["label"] == ""


def test_optional_link_with_label_but_no_target_is_invalid():
    block = LinkBlock(required=False)
    with pytest.raises(StructBlockValidationError) as exc:
        clean(block, {"label": "Guides", "page": None, "url": ""})
    assert set(exc.value.block_errors) == {"page", "url"}


def test_label_is_required():
    block = LinkBlock()
    with pytest.raises(StructBlockValidationError) as exc:
        clean(block, {"label": "", "page": None, "url": "https://example.com"})
    assert "label" in exc.value.block_errors
