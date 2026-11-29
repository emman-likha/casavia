import pytest


@pytest.mark.django_db
def test_returns_the_serialized_draft(client, publish_article, preview_token):
    article = publish_article("Renting")
    article.title = "Renting (draft)"
    content_type, token, _ = preview_token(article)

    res = client.get("/api/cms/preview", {"content_type": content_type, "token": token})

    assert res.status_code == 200
    assert res.json()["title"] == "Renting (draft)"
    assert res.json()["type"] == "article"


@pytest.mark.django_db
def test_drafts_are_never_cached(client, publish_article, preview_token):
    content_type, token, _ = preview_token(publish_article("Renting"))
    res = client.get("/api/cms/preview", {"content_type": content_type, "token": token})
    assert "no-store" in res["Cache-Control"]


@pytest.mark.django_db
def test_invalid_token_is_404(client):
    res = client.get("/api/cms/preview", {"content_type": "cms.articlepage", "token": "forged"})
    assert res.status_code == 404


@pytest.mark.django_db
def test_missing_parameters_are_rejected(client):
    assert client.get("/api/cms/preview").status_code in (400, 422)
