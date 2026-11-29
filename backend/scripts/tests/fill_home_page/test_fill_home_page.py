import pytest
from wagtail.images.models import Image

from home.models import HomePage
from scripts.fill_home_page import PLACEHOLDER_TITLE, fill_home_page


@pytest.mark.django_db
def test_publishes_the_filled_home_page(home_page):
    fill_home_page(site_url="https://casavia.example")

    live = HomePage.objects.get(id=home_page.id)
    assert [block.block_type for block in live.body] == ["hero", "featured_guides", "value_points", "cta_band"]
    assert live.seo_title == "Property guides for buyers, sellers, renters and investors"
    assert live.search_description.startswith("Clear, independent guides")
    assert live.live
    assert not live.has_unpublished_changes


@pytest.mark.django_db
def test_draft_mode_leaves_the_live_page_alone(home_page):
    fill_home_page(site_url="https://casavia.example", publish=False)

    live = HomePage.objects.get(id=home_page.id)
    assert len(live.body) == 0
    assert live.has_unpublished_changes
    draft = live.get_latest_revision_as_object()
    assert draft.body[0].block_type == "hero"


@pytest.mark.django_db
def test_running_twice_is_safe(home_page):
    fill_home_page(site_url="https://casavia.example")
    fill_home_page(site_url="https://casavia.example")

    live = HomePage.objects.get(id=home_page.id)
    assert len(live.body) == 4
    assert Image.objects.filter(title=PLACEHOLDER_TITLE).count() == 1
    # Each run is a new revision, so earlier content stays in the page history.
    assert live.revisions.count() == 2


@pytest.mark.django_db
def test_fails_clearly_without_a_home_page():
    from wagtail.models import Site

    Site.objects.all().delete()
    with pytest.raises(SystemExit, match="No default Wagtail site"):
        fill_home_page(site_url="https://casavia.example")
