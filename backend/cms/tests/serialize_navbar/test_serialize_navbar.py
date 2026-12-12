from cms.models import Navbar
from cms.serializers import serialize_navbar


def test_serializes_defaults_and_optional_fields():
    defaults = serialize_navbar(Navbar())
    assert defaults["primary_action"] == {"label": "Get in touch", "href": "/#contact"}

    empty = serialize_navbar(Navbar(links=[], primary_action=[], locale_links=[]))
    assert empty["links"] == []
    assert empty["primary_action"] is None
    assert empty["locale_links"] == []
