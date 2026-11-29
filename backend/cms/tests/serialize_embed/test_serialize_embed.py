from types import SimpleNamespace
from unittest.mock import patch

from wagtail.embeds.blocks import EmbedValue
from wagtail.embeds.exceptions import EmbedNotFoundException

from cms.serializers import serialize_embed

URL = "https://www.youtube.com/watch?v=abc"


def test_none_is_none():
    assert serialize_embed(None) is None


def test_embed_with_provider_html():
    fake = SimpleNamespace(html='<iframe src="x"></iframe>', width=640, height=360, title="Tour")
    with patch("cms.serializers.get_embed", return_value=fake):
        data = serialize_embed(EmbedValue(URL))
    assert data == {"url": URL, "html": '<iframe src="x"></iframe>', "width": 640, "height": 360, "title": "Tour"}


def test_embed_that_cannot_be_fetched_keeps_url():
    with patch("cms.serializers.get_embed", side_effect=EmbedNotFoundException):
        data = serialize_embed(EmbedValue(URL))
    assert data == {"url": URL, "html": None, "width": None, "height": None, "title": ""}


def test_network_error_keeps_url():
    with patch("cms.serializers.get_embed", side_effect=OSError("offline")):
        assert serialize_embed(EmbedValue(URL))["html"] is None
