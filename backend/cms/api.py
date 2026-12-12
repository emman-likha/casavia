"""Read-only JSON API that the Next.js frontend renders the public site from."""

from django.http import Http404, HttpResponse
from ninja import Router

from cms.models import CATEGORY_CHOICES
from cms.queries import (
    find_listing,
    find_page,
    find_preview_page,
    guides_listing,
    public_pages,
)
from cms.serializers import page_path, page_type, serialize_page, serialize_page_card

GUIDES_PER_PAGE = 9

router = Router(tags=["cms"])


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
    """The unsaved draft shown in Wagtail's preview panel (frontend/app/cms-preview).

    Only works with a fresh, signed token from the preview panel. Never cached.
    """
    response["Cache-Control"] = "no-store"
    page = find_preview_page(content_type, token)
    if page is None:
        raise Http404("Preview link is invalid or has expired")
    return serialize_page(page)
