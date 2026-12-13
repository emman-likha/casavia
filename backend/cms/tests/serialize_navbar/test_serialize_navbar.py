from cms.models import Navbar
from cms.serializers import serialize_navbar


def test_serializes_defaults_and_optional_fields():
    defaults = serialize_navbar(Navbar())
    assert defaults["primary_action"] == {"label": "Get in touch", "href": "/#contact"}

    empty = serialize_navbar(Navbar(links=[], primary_action=[], locale_links=[]))
    assert empty["links"] == []
    assert empty["primary_action"] is None
    assert empty["locale_links"] == []


def test_preview_identifies_links_by_their_unfiltered_stream_position():
    navbar = Navbar(links=[
        ("link", {"label": "Missing destination"}),
        ("link", {"label": "Guides", "url": "/guides"}),
    ])

    assert serialize_navbar(navbar)["links"] == [{"label": "Guides", "href": "/guides"}]
    assert serialize_navbar(navbar, preview=True)["links"][0]["edit_path"].endswith(":1")
