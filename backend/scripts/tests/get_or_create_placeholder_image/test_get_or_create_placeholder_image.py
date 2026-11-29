import pytest
from wagtail.images.models import Image

from scripts.fill_home_page import PLACEHOLDER_TITLE, get_or_create_placeholder_image


@pytest.mark.django_db
def test_creates_a_large_landscape_placeholder():
    image = get_or_create_placeholder_image()
    assert image.title == PLACEHOLDER_TITLE
    assert (image.width, image.height) == (1600, 900)
    assert image.file.name.endswith(".png")


@pytest.mark.django_db
def test_reuses_the_existing_placeholder():
    first = get_or_create_placeholder_image()
    second = get_or_create_placeholder_image()
    assert first.id == second.id
    assert Image.objects.filter(title=PLACEHOLDER_TITLE).count() == 1
