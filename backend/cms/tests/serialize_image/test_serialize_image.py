import pytest
from django.test import override_settings

from cms.serializers import serialize_image


def test_none_image_is_none():
    assert serialize_image(None) is None


@pytest.mark.django_db
@override_settings(WAGTAILADMIN_BASE_URL="http://cms.test")
def test_image_has_absolute_rendition_url_and_size(image):
    data = serialize_image(image, "fill-60x40")
    assert data["url"].startswith("http://cms.test/media/images/")
    assert (data["width"], data["height"]) == (60, 40)


@pytest.mark.django_db
def test_alt_defaults_to_image_title(image):
    assert serialize_image(image, "fill-60x40")["alt"] == "Courtyard"


@pytest.mark.django_db
def test_explicit_alt_wins_even_when_empty(image):
    # Decorative images pass alt="" and must keep it empty.
    assert serialize_image(image, "fill-60x40", alt="")["alt"] == ""
    assert serialize_image(image, "fill-60x40", alt="A villa")["alt"] == "A villa"
