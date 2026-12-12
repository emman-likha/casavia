"""Shared fixtures for cms block tests."""

import pytest
from wagtail.images.models import Image
from wagtail.images.tests.utils import get_test_image_file
from wagtail.models import Page

from cms.models import ArticlePage


def clean_block(block, raw):
    """Run a raw (JSON-style) value through the block the way the admin does on save."""
    return block.clean(block.to_python(raw))


@pytest.fixture
def home_page():
    return Page.objects.get(depth=2)


@pytest.fixture
def image():
    return Image.objects.create(title="Courtyard", file=get_test_image_file())


@pytest.fixture
def make_article(home_page):
    def _make(title="Renting in Singapore"):
        article = ArticlePage(title=title)
        home_page.add_child(instance=article)
        return article

    return _make


@pytest.fixture
def publish_article(home_page):
    """Create and publish an ArticlePage (sets first/last_published_at like the admin does)."""

    def _publish(title="Renting in Singapore", **fields):
        article = ArticlePage(title=title, **fields)
        home_page.add_child(instance=article)
        article.save_revision().publish()
        article.refresh_from_db()
        return article

    return _publish


@pytest.fixture
def guides_page(home_page):
    """A published Guides listing page at /guides."""
    from cms.models import GuidesIndexPage

    index = GuidesIndexPage(title="Guides", slug="guides", intro="Practical, independent advice.")
    home_page.add_child(instance=index)
    index.save_revision().publish()
    index.refresh_from_db()
    return index


@pytest.fixture
def publish_guide(guides_page):
    """Create and publish an ArticlePage inside the Guides listing."""

    def _publish(title="Renting in Singapore", **fields):
        article = ArticlePage(title=title, **fields)
        guides_page.add_child(instance=article)
        article.save_revision().publish()
        article.refresh_from_db()
        return article

    return _publish


@pytest.fixture
def preview_token(rf):
    """Simulate the editor's preview panel: returns (content_type, token) for a page's unsaved edits."""
    from urllib.parse import parse_qs, urlparse

    def _preview(page):
        response = page.serve_preview(rf.get("/admin/"), page.default_preview_mode)
        html = response.content.decode()
        src = html.split('src="', 1)[1].split('"', 1)[0].replace("&amp;", "&")
        query = parse_qs(urlparse(src).query)
        return query["content_type"][0], query["token"][0], src

    return _preview


@pytest.fixture
def url_link():
    return {"label": "Explore guides", "page": None, "url": "https://example.com/guides"}


@pytest.fixture
def empty_link():
    return {"label": "", "page": None, "url": ""}


@pytest.fixture
def folder(home_page):
    """A second published article listing (folder) "Tips" at /tips."""
    from cms.models import GuidesIndexPage

    tips = GuidesIndexPage(title="Tips", slug="tips")
    home_page.add_child(instance=tips)
    tips.save_revision().publish()
    tips.refresh_from_db()
    return tips


@pytest.fixture
def publish_in_folder(folder):
    """Create and publish an ArticlePage inside the "Tips" folder."""

    def _publish(title="Tip one", **fields):
        article = ArticlePage(title=title, **fields)
        folder.add_child(instance=article)
        article.save_revision().publish()
        article.refresh_from_db()
        return article

    return _publish
