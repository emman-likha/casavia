import pytest

from cms.queries import public_pages


@pytest.mark.django_db
def test_keeps_folders_and_their_articles(folder, publish_in_folder):
    article = publish_in_folder()
    ids = set(public_pages().values_list("id", flat=True))
    assert {folder.id, article.id} <= ids


@pytest.mark.django_db
def test_keeps_home_and_other_pages(home_page, guides_page):
    ids = set(public_pages().values_list("id", flat=True))
    assert {home_page.id, guides_page.id} <= ids
