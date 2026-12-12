import pytest

from cms.models import Navbar


@pytest.mark.django_db
def test_navbar_starts_with_design_links_and_saves_editor_changes():
    navbar = Navbar.load()
    assert navbar.brand == "Casavia"
    assert [block.value["label"] for block in navbar.links] == ["Guides", "Destinations", "About", "Contact"]
    assert navbar.primary_action[0].value["label"] == "Get in touch"

    navbar.links = []
    navbar.save()
    assert not Navbar.load().links
