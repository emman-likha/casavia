import pytest
from wagtail.images.models import Image
from wagtail.images.tests.utils import get_test_image_file

from home.models import HomePage
from scripts.fill_home_page import build_home_body


@pytest.fixture
def image():
    return Image.objects.create(title="Hero", file=get_test_image_file())


def blocks(body):
    return {block["type"]: block["value"] for block in body}


@pytest.mark.django_db
def test_sections_follow_the_home_design(image):
    body = build_home_body(image, "https://casavia.example")
    assert [block["type"] for block in body] == ["hero", "featured_guides", "value_points", "cta_band"]


@pytest.mark.django_db
def test_hero_uses_the_design_copy_and_image(image):
    hero = blocks(build_home_body(image, "https://casavia.example"))["hero"]
    assert hero["eyebrow"] == "Property, explained properly"
    assert hero["headline"] == "Find a place to call home,"
    assert hero["headline_emphasis"] == "wherever the world takes you."
    assert hero["image"] == image.id
    assert hero["primary_cta"] == {"label": "Explore guides", "page": None, "url": "https://casavia.example/guides"}


@pytest.mark.django_db
def test_site_url_trailing_slash_is_ignored(image):
    hero = blocks(build_home_body(image, "https://casavia.example/"))["hero"]
    assert hero["secondary_cta"]["url"] == "https://casavia.example/destinations"


@pytest.mark.django_db
def test_value_points_and_newsletter_band(image):
    body = blocks(build_home_body(image, "https://casavia.example"))
    assert [item["title"] for item in body["value_points"]["items"]] == [
        "Local knowledge, global view",
        "Plain-language guidance",
        "Independent, honest advice",
    ]
    assert body["cta_band"]["variant"] == "newsletter"
    assert body["cta_band"]["button_label"] == "Get the guide digest"
    assert body["cta_band"]["note_link"]["label"] == "Send us an enquiry"


@pytest.mark.django_db
def test_body_passes_the_same_validation_as_publishing_in_the_admin(image):
    stream_block = HomePage._meta.get_field("body").stream_block
    raw = [{"type": block["type"], "value": block["value"]} for block in build_home_body(image, "https://x.test")]
    stream_block.clean(stream_block.to_python(raw))  # raises if any field is invalid
