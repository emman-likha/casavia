import pytest

from cms.models import CATEGORY_CHOICES


@pytest.mark.django_db
def test_returns_cards_paging_and_categories(client, publish_guide):
    publish_guide("Renting in Singapore", category="renting", intro="Deposits and fees.")

    res = client.get("/api/cms/guides")

    assert res.status_code == 200
    data = res.json()
    assert data["total"] == 1
    assert data["page"] == 1
    assert data["pages"] == 1
    assert data["category"] == ""
    assert data["items"][0]["path"] == "/guides/renting-in-singapore"
    assert data["items"][0]["category"] == {"value": "renting", "label": "Renting"}
    assert [c["value"] for c in data["categories"]] == [value for value, _ in CATEGORY_CHOICES]


@pytest.mark.django_db
def test_filters_by_category(client, publish_guide):
    publish_guide("Buy", category="buying")
    publish_guide("Rent", category="renting")

    data = client.get("/api/cms/guides", {"category": "buying"}).json()

    assert [item["title"] for item in data["items"]] == ["Buy"]
    assert data["category"] == "buying"


@pytest.mark.django_db
def test_counts_pages_of_nine(client, publish_guide):
    for n in range(10):
        publish_guide(f"Guide {n}")

    first = client.get("/api/cms/guides").json()
    second = client.get("/api/cms/guides", {"page": 2}).json()

    assert first["pages"] == 2
    assert len(first["items"]) == 9
    assert len(second["items"]) == 1


@pytest.mark.django_db
@pytest.mark.parametrize("params", [{"category": "castles"}, {"page": 5}, {"page": 0}])
def test_404_for_bad_category_or_page(client, guides_page, params):
    assert client.get("/api/cms/guides", params).status_code == 404


@pytest.mark.django_db
def test_404_without_a_guides_page(client):
    assert client.get("/api/cms/guides").status_code == 404


@pytest.mark.django_db
def test_path_lists_only_that_listings_articles(client, publish_guide, publish_in_folder):
    publish_guide("Guide one")
    publish_in_folder("Tip one")
    data = client.get("/api/cms/guides", {"path": "/tips"}).json()
    assert [card["title"] for card in data["items"]] == ["Tip one"]
    assert data["total"] == 1


@pytest.mark.django_db
def test_without_path_lists_guides(client, publish_guide, publish_in_folder):
    publish_guide("Guide one")
    publish_in_folder("Tip one")
    data = client.get("/api/cms/guides").json()
    assert [card["title"] for card in data["items"]] == ["Guide one"]


@pytest.mark.django_db
def test_unknown_path_is_404(client, guides_page):
    assert client.get("/api/cms/guides", {"path": "/nope"}).status_code == 404


@pytest.mark.django_db
def test_path_to_an_article_is_404(client, publish_guide):
    publish_guide("Guide one", slug="guide-one")
    assert client.get("/api/cms/guides", {"path": "/guides/guide-one"}).status_code == 404
