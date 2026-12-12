import pytest


@pytest.mark.django_db
def test_page_endpoint_returns_home(client):
    res = client.get("/api/cms/page", {"path": "/"})
    assert res.status_code == 200
    assert res.json()["type"] == "home"


@pytest.mark.django_db
def test_page_endpoint_returns_article(client, publish_article):
    publish_article("Renting")
    res = client.get("/api/cms/page", {"path": "/renting"})
    assert res.status_code == 200
    assert res.json()["title"] == "Renting"


@pytest.mark.django_db
def test_page_endpoint_404_for_unknown_path(client):
    res = client.get("/api/cms/page", {"path": "/nope"})
    assert res.status_code == 404


@pytest.mark.django_db
def test_pages_endpoint_lists_indexable_pages(client, publish_article):
    publish_article("Shown")
    publish_article("Hidden from search", noindex=True)
    res = client.get("/api/cms/pages")
    assert res.status_code == 200
    paths = [p["path"] for p in res.json()]
    assert "/" in paths
    assert "/shown" in paths
    assert "/hidden-from-search" not in paths
    assert set(res.json()[0]) == {"path", "title", "type", "updated"}


@pytest.mark.django_db
def test_pages_endpoint_lists_folders(client, publish_in_folder):
    publish_in_folder("Tip one", slug="tip-one")
    paths = [page["path"] for page in client.get("/api/cms/pages").json()]
    assert "/tips" in paths
    assert "/tips/tip-one" in paths


@pytest.mark.django_db
def test_page_endpoint_serves_folder_as_listing(client, folder):
    response = client.get("/api/cms/page", {"path": "/tips"})
    assert response.status_code == 200
    assert response.json()["type"] == "guides"
