import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import CtaBandBlock
from cms.tests.conftest import clean_block


def raw_band(empty_link, **overrides):
    raw = {
        "variant": "newsletter",
        "eyebrow": "",
        "heading": "Thinking about your next move?",
        "text": "",
        "button_label": "Get the guide digest",
        "button_link": empty_link,
        "note": "",
        "note_link": empty_link,
    }
    raw.update(overrides)
    return raw


def test_newsletter_without_link_is_valid(empty_link):
    value = clean_block(CtaBandBlock(), raw_band(empty_link))
    assert value["variant"] == "newsletter"


def test_enquiry_without_link_is_invalid(empty_link):
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(CtaBandBlock(), raw_band(empty_link, variant="enquiry"))
    assert "button_link" in exc.value.block_errors


def test_draft_allows_enquiry_without_link(empty_link):
    block = CtaBandBlock()
    value = block.clean_deferred(block.to_python(raw_band(empty_link, variant="enquiry")))
    assert value["variant"] == "enquiry"


def test_enquiry_with_url_link_is_valid(empty_link, url_link):
    raw = raw_band(empty_link, variant="enquiry", button_link=url_link)
    value = clean_block(CtaBandBlock(), raw)
    assert value["button_link"]["url"] == "https://example.com/guides"


def test_newsletter_with_eyebrow_note_and_note_link_is_valid(empty_link):
    note_link = {"label": "Send us an enquiry", "page": None, "url": "https://example.com/contact"}
    raw = raw_band(
        empty_link,
        eyebrow="Talk to us",
        note="One email a month, unsubscribe any time.",
        note_link=note_link,
    )
    value = clean_block(CtaBandBlock(), raw)
    assert value["eyebrow"] == "Talk to us"
    assert value["note"] == "One email a month, unsubscribe any time."
    assert value["note_link"]["label"] == "Send us an enquiry"


@pytest.mark.django_db
def test_note_link_with_page_and_url_is_invalid(empty_link, home_page):
    both = {"label": "Send us an enquiry", "page": home_page.id, "url": "https://example.com/contact"}
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(CtaBandBlock(), raw_band(empty_link, note_link=both))
    assert "note_link" in exc.value.block_errors
