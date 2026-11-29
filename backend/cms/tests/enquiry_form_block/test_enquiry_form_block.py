import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import EnquiryFormBlock
from cms.tests.conftest import clean_block


def test_heading_only_is_valid():
    raw = {"heading": "Send us an enquiry", "intro": "", "success_message": "Thanks!"}
    value = clean_block(EnquiryFormBlock(), raw)
    assert value["heading"] == "Send us an enquiry"


def test_success_message_default():
    default = EnquiryFormBlock().child_blocks["success_message"].get_default()
    assert default == "Thanks, we'll be in touch soon."


def test_missing_heading_is_invalid():
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(EnquiryFormBlock(), {"heading": "", "intro": "", "success_message": "Thanks!"})
    assert "heading" in exc.value.block_errors
