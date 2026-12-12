from cms.models import Footer
from cms.serializers import serialize_footer


def test_serializes_saved_fields_and_skips_missing_link_targets():
    footer = Footer(email="contact@example.com", legal_links=[
        ("link", {"label": "Privacy", "url": "/privacy"}),
        ("link", {"label": "Missing"}),
    ])

    data = serialize_footer(footer)
    assert data["email"] == "contact@example.com"
    assert data["legal_links"] == [{"label": "Privacy", "href": "/privacy"}]
    assert data["social_links"] == []
