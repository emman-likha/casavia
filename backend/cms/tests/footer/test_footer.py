import pytest

from cms.models import Footer


@pytest.mark.django_db
def test_footer_has_default_topics_and_optional_contact_details():
    footer = Footer.load()
    assert [block.value["label"] for block in footer.topic_links] == ["Buying", "Selling", "Renting", "Investing"]
    assert not footer.email and not footer.social_links and not footer.legal_links

    footer.email = "hello@example.com"
    footer.save()
    assert Footer.load().email == "hello@example.com"
