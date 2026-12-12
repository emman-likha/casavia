"""Read-only JSON API that the Next.js frontend renders the public site from."""

import json
from typing import Literal

from django.contrib.contenttypes.models import ContentType
from django.core.signing import BadSignature, TimestampSigner
from django.http import Http404, HttpResponse
from ninja import Router
from wagtail_headless_preview.models import PagePreview

from cms.models import CATEGORY_CHOICES, Footer, Navbar
from cms.navigation_previews import NAVIGATION_PREVIEW_SALT
from cms.queries import (
    PREVIEW_MAX_AGE,
    find_listing,
    find_page,
    find_preview_page,
    guides_listing,
    public_pages,
)
from cms.serializers import (
    page_path,
    page_type,
    serialize_footer,
    serialize_navbar,
    serialize_page,
    serialize_page_card,
)

GUIDES_PER_PAGE = 9

router = Router(tags=["cms"])


@router.get("/navigation")
def get_navigation(request):
    """Site-wide navigation, with model defaults until an editor saves each setting."""
    navbar = Navbar.objects.first() or Navbar()
    footer = Footer.objects.first() or Footer()

    return {
        "navbar": serialize_navbar(navbar),
        "footer": serialize_footer(footer),
    }


@router.get("/navigation/preview")
def get_navigation_preview(request, response: HttpResponse, token: str, navigator: Literal["navbar", "footer"] = "navbar"):
    """Read an unsaved snapshot using a fresh token from the corresponding Wagtail editor."""
    model = Navbar if navigator == "navbar" else Footer
    try:
        TimestampSigner(salt=NAVIGATION_PREVIEW_SALT.format(navigator)).unsign(token, max_age=PREVIEW_MAX_AGE)
        preview = PagePreview.objects.get(content_type=ContentType.objects.get_for_model(model), token=token)
    except (BadSignature, PagePreview.DoesNotExist) as error:
        raise Http404(f"{model._meta.verbose_name} preview link is invalid or has expired") from error

    response["Cache-Control"] = "no-store"
    return json.loads(preview.content_json)


@router.get("/pages")
def list_pages(request):
    """Every page search engines may index (for the sitemap)."""
    pages = []
    for page in public_pages().specific().order_by("path"):
        if getattr(page, "noindex", False):
            continue
        pages.append(
            {
                "path": page_path(page),
                "title": page.title,
                "type": page_type(page),
                "updated": page.last_published_at.isoformat() if page.last_published_at else None,
            }
        )
    return pages


@router.get("/page")
def get_page(request, path: str = "/"):
    """One page by its frontend path, e.g. ?path=/ or ?path=/renting-in-singapore."""
    page = find_page(path)
    if page is None:
        raise Http404("No page at this path")
    return serialize_page(page)


@router.get("/guides")
def list_guides(request, path: str = "/guides", category: str = "", page: int = 1):
    """One page of the article listing at path (Guides, Tips, ...), newest first, optionally of one category."""
    index = find_listing(path)
    if index is None:
        raise Http404("No article listing at this path")
    try:
        articles, total = guides_listing(index, category, page, GUIDES_PER_PAGE)
    except ValueError as error:
        raise Http404(str(error)) from error
    return {
        "items": [serialize_page_card(article) for article in articles],
        "total": total,
        "page": page,
        "pages": max(1, -(-total // GUIDES_PER_PAGE)),
        "category": category,
        "categories": [{"value": value, "label": label} for value, label in CATEGORY_CHOICES],
    }


@router.get("/preview")
def get_preview(request, response: HttpResponse, content_type: str, token: str):
    """The unsaved page draft shown in Wagtail's preview panel at /cms-preview.

    Only works with a fresh, signed token from the preview panel. Never cached.
    """
    response["Cache-Control"] = "no-store"
    page = find_preview_page(content_type, token)
    if page is None:
        raise Http404("Preview link is invalid or has expired")
    return serialize_page(page)
