import pytest

from cms.models import ArticlePage
from cms.serializers import latest_guides_source


def test_all_gives_none():
    assert latest_guides_source({"source": "all", "source_page": None}) is None


def test_missing_source_gives_none():
    assert latest_guides_source({}) is None


@pytest.mark.django_db
def test_this_page_source_without_saved_page_is_empty():
    assert latest_guides_source({"source": "page", "source_page": None}, page=ArticlePage(title="New")) is False


def test_this_page_source_without_any_page_is_empty():
    assert latest_guides_source({"source": "page", "source_page": None}) is False


@pytest.mark.django_db
def test_this_page_gives_the_page(guides_page):
    assert latest_guides_source({"source": "page", "source_page": None}, page=guides_page) == guides_page


@pytest.mark.django_db
def test_chosen_gives_the_chosen_page(guides_page, home_page):
    assert latest_guides_source({"source": "chosen", "source_page": guides_page}, page=home_page) == guides_page


@pytest.mark.django_db
def test_chosen_source_unpublished_page_is_empty(guides_page):
    guides_page.unpublish()
    guides_page.refresh_from_db()
    assert latest_guides_source({"source": "chosen", "source_page": guides_page}) is False


def test_chosen_source_without_page_is_empty():
    assert latest_guides_source({"source": "chosen", "source_page": None}) is False


@pytest.mark.django_db
def test_chosen_draft_folder_gives_nothing(folder):
    # A folder is a public listing page now, so an unpublished one shows nothing like any page.
    folder.unpublish()
    folder.refresh_from_db()
    assert latest_guides_source({"source": "chosen", "source_page": folder}) is False
