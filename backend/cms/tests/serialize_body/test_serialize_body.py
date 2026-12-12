import pytest

from cms.models import ArticlePage
from cms.serializers import serialize_body

LINK = {"label": "", "page": None, "url": ""}


def body(raw_blocks):
    stream_block = ArticlePage._meta.get_field("body").stream_block
    return stream_block.to_python([{"type": t, "value": v, "id": f"id-{i}"} for i, (t, v) in enumerate(raw_blocks)])


def featured(mode, count=6, guides=(), featured_guide=None, source="all", source_page=None):
    return {
        "heading": "Latest guides",
        "featured_guide": featured_guide,
        "mode": mode,
        "source": source,
        "source_page": source_page,
        "guides": list(guides),
        "count": count,
        "view_all": LINK,
    }


def test_blocks_keep_type_id_and_order():
    data = serialize_body(body([("quote", {"quote": "Q", "attribution": ""}), ("rich_text", "<p>Hi</p>")]))
    assert [(b["type"], b["id"]) for b in data] == [("quote", "id-0"), ("rich_text", "id-1")]
    assert data[0]["value"]["quote"] == "Q"


def test_empty_body_is_empty_list():
    assert serialize_body(body([])) == []


@pytest.mark.django_db
def test_latest_mode_fills_guides_with_newest_articles(publish_article):
    publish_article("Old")
    publish_article("New")
    data = serialize_body(body([("featured_guides", featured("latest", count=1))]))
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["New"]


@pytest.mark.django_db
def test_latest_mode_skips_the_featured_guide(publish_article):
    publish_article("Old")
    new = publish_article("New")
    data = serialize_body(body([("featured_guides", featured("latest", count=5, featured_guide=new.id))]))
    assert data[0]["value"]["featured_guide"]["title"] == "New"
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["Old"]


@pytest.mark.django_db
def test_manual_mode_keeps_hand_picked_order(publish_article):
    first = publish_article("First")
    second = publish_article("Second")
    data = serialize_body(body([("featured_guides", featured("manual", guides=[second.id, first.id]))]))
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["Second", "First"]


@pytest.mark.django_db
def test_unpublished_hand_picked_guide_is_dropped(publish_article):
    shown = publish_article("Shown")
    hidden = publish_article("Hidden")
    hidden.unpublish()
    data = serialize_body(body([("related_guides", {"heading": "Related", "guides": [hidden.id, shown.id]})]))
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["Shown"]


@pytest.mark.django_db
def test_block_without_source_defaults_to_all(publish_article):
    publish_article("Old")
    publish_article("New")
    raw = featured("latest")
    del raw["source"], raw["source_page"]
    data = serialize_body(body([("featured_guides", raw)]))
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["New", "Old"]


@pytest.mark.django_db
def test_this_page_source_lists_only_its_children(guides_page, publish_guide, publish_article):
    publish_guide("In guides")
    publish_article("Under home")
    data = serialize_body(body([("featured_guides", featured("latest", source="page"))]), page=guides_page)
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["In guides"]


@pytest.mark.django_db
def test_chosen_source_lists_the_chosen_pages_articles(home_page, guides_page, publish_guide, publish_article):
    publish_guide("In guides")
    publish_article("Under home")
    raw = featured("latest", source="chosen", source_page=guides_page.id)
    data = serialize_body(body([("featured_guides", raw)]), page=home_page)
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["In guides"]


@pytest.mark.django_db
def test_this_page_source_on_unsaved_page_is_empty(publish_article):
    publish_article("Any")
    data = serialize_body(body([("featured_guides", featured("latest", source="page"))]), page=ArticlePage(title="New"))
    assert data[0]["value"]["guides"] == []


@pytest.mark.django_db
def test_manual_mode_ignores_source(publish_article):
    first = publish_article("First")
    second = publish_article("Second")
    raw = featured("manual", guides=[second.id, first.id], source="page")
    data = serialize_body(body([("featured_guides", raw)]))
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["Second", "First"]


@pytest.mark.django_db
def test_chosen_folder_lists_its_articles(home_page, folder, publish_in_folder, publish_article):
    publish_in_folder("Tip one")
    publish_article("Under home")
    raw = featured("latest", source="chosen", source_page=folder.id)
    data = serialize_body(body([("featured_guides", raw)]), page=home_page)
    assert [card["title"] for card in data[0]["value"]["guides"]] == ["Tip one"]
