import pytest

from cms.models import Navbar
from cms.serializers import serialize_navigation_links


@pytest.mark.django_db
def test_preserves_link_order_and_omits_unpublished_targets(guides_page, publish_guide):
    article = publish_guide("Private guide")
    article.unpublish()
    navbar = Navbar(links=[
        ("link", {"label": "Private guide", "page": article}),
        ("link", {"label": "Guides", "page": guides_page}),
        ("link", {"label": "About", "url": "/#about"}),
    ])

    assert serialize_navigation_links(navbar.links) == [
        {"label": "Guides", "href": "/guides"},
        {"label": "About", "href": "/#about"},
    ]
    assert serialize_navigation_links([]) == []
