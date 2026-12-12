"""Look up the pages the public site may show."""

from django.apps import apps
from django.core.signing import BadSignature
from wagtail.models import Page, Site
from wagtail_headless_preview.models import HeadlessPreviewMixin

# Preview links in the editor are refreshed on every change; older ones stop working.
PREVIEW_MAX_AGE = 60 * 60  # seconds


def _default_site():
    return Site.objects.filter(is_default_site=True).first() or Site.objects.first()


def site_pages():
    """Live, public pages of the default site, including its root (the Home page)."""
    site = _default_site()
    if site is None:
        return Page.objects.none()
    return Page.objects.live().public().descendant_of(site.root_page, inclusive=True)


def public_pages():
    """Every page the public site may show (article listings and their articles included)."""
    return site_pages()


def find_page(path):
    """The specific live page at a frontend path ("/", "/renting", "guides/lisbon/"), or None."""
    site = _default_site()
    if site is None:
        return None
    slugs = path.strip("/")
    url_path = site.root_page.url_path + (f"{slugs}/" if slugs else "")
    page = public_pages().filter(url_path=url_path).first()
    return page.specific if page else None


def find_listing(path):
    """The live article listing (Guides, Tips, ...) at a frontend path, or None for any other page."""
    from cms.models import GuidesIndexPage

    page = find_page(path)
    return page if isinstance(page, GuidesIndexPage) else None


def guides_listing(index, category="", page=1, per_page=9):
    """One page of the guides directly below index, newest first, optionally of one category.

    Returns (articles, total). Raises ValueError for an unknown category, page < 1, or a page
    past the end (page 1 of an empty listing is fine).
    """
    from cms.models import CATEGORY_CHOICES, ArticlePage

    if category and category not in dict(CATEGORY_CHOICES):
        raise ValueError(f"Unknown category: {category}")
    if page < 1 or per_page < 1:
        raise ValueError("page and per_page start at 1")
    articles = ArticlePage.objects.live().public().child_of(index)
    if category:
        articles = articles.filter(category=category)
    total = articles.count()
    if page > 1 and (page - 1) * per_page >= total:
        raise ValueError(f"Page {page} is past the end")
    start = (page - 1) * per_page
    return list(articles.order_by("-first_published_at", "-id")[start : start + per_page]), total


def find_preview_page(content_type, token):
    """The unsaved draft behind a preview token from Wagtail's preview panel, or None.

    content_type is "app_label.modelname" (e.g. "cms.articlepage"). The token is signed with
    SECRET_KEY and expires after PREVIEW_MAX_AGE, so drafts can't be read without a fresh link.
    """
    try:
        app_label, model_name = content_type.split(".")
        model = apps.get_model(app_label, model_name)
    except (ValueError, LookupError):
        return None
    if not issubclass(model, HeadlessPreviewMixin):
        return None
    try:
        model.get_preview_signer().unsign(token, max_age=PREVIEW_MAX_AGE)
        return model.get_page_from_preview_token(token)
    except BadSignature:  # also covers SignatureExpired
        return None
