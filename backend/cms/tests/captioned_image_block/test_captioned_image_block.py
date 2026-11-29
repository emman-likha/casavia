import pytest
from wagtail.blocks import StructBlockValidationError
from wagtail.images.models import Image
from wagtail.images.tests.utils import get_test_image_file

from cms.blocks import CaptionedImageBlock


@pytest.fixture
def image():
    return Image.objects.create(title="Villa", file=get_test_image_file())


def clean(raw):
    block = CaptionedImageBlock()
    return block.clean(block.to_python(raw))


@pytest.mark.django_db
def test_image_with_alt_text_is_valid(image):
    value = clean({"image": {"image": image.id, "alt_text": "A villa", "decorative": False}, "caption": ""})
    assert value["image"].id == image.id
    assert value["image"].contextual_alt_text == "A villa"
    assert value["caption"] == ""


@pytest.mark.django_db
def test_missing_alt_text_is_invalid(image):
    with pytest.raises(StructBlockValidationError) as exc:
        clean({"image": {"image": image.id, "alt_text": "", "decorative": False}, "caption": ""})
    assert "image" in exc.value.block_errors


@pytest.mark.django_db
def test_missing_image_is_invalid():
    with pytest.raises(StructBlockValidationError) as exc:
        clean({"image": {"image": None, "alt_text": "", "decorative": False}, "caption": "A caption"})
    assert "image" in exc.value.block_errors
