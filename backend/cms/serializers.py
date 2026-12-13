"""Turn Wagtail pages and StreamField blocks into the JSON the Next.js frontend renders.

Wagtail is the source of truth: the frontend never sees IDs it has to look up again.
Pages become cards with a frontend path, images become absolute rendition URLs,
links become {label, href, external}, and rich text gets its internal links expanded.
"""

from urllib.parse import urlparse

from django.conf import settings
from wagtail import blocks
from wagtail.embeds.blocks import EmbedBlock
from wagtail.embeds.embeds import get_embed
from wagtail.images.blocks import ImageBlock, ImageChooserBlock
from wagtail.rich_text import expand_db_html

from cms.blocks import LinkBlock

CARD_IMAGE = "fill-600x400"
CONTENT_IMAGE = "width-1600"
SOCIAL_IMAGE = "fill-1200x630"

PAGE_TYPES = {
    "HomePage": "home",
    "ArticlePage": "article",
    "GuidesIndexPage": "guides",
}

WORDS_PER_MINUTE = 200


def page_path(page):
    """Frontend path of a page: "/" for the site root, "/slug" (no trailing slash) below it."""
    if page is None:
        return None
    url = page.get_url()
    if url is None:
        return None
    path = urlparse(url).path
    return path.rstrip("/") or "/"


def page_type(page):
    """Short type name the frontend switches on ("home", "article", ...)."""
    specific_class = page.specific_class or type(page)
    return PAGE_TYPES.get(specific_class.__name__, specific_class._meta.model_name)


def absolute_url(url):
    if url.startswith(("http://", "https://")):
        return url
    return settings.WAGTAILADMIN_BASE_URL.rstrip("/") + url


def serialize_image(image, filter_spec=CONTENT_IMAGE, alt=None):
    """Rendition URL, size and alt text. Pass alt="" for decorative images."""
    if image is None:
        return None
    rendition = image.get_rendition(filter_spec)
    return {
        "url": absolute_url(rendition.url),
        "width": rendition.width,
        "height": rendition.height,
        "alt": image.default_alt_text if alt is None else alt,
    }


def serialize_link(value):
    """A LinkBlock value as {label, href, external}, or None when it has no live target."""
    page, url = value.get("page"), value.get("url")
    if url:
        return {"label": value["label"], "href": url, "external": True}
    if page is not None and page.live:
        return {"label": value["label"], "href": page_path(page), "external": False}
    return None


def serialize_navigation_links(stream, preview_field=None):
    """Serialize configured destinations in order, omitting unpublished or missing pages."""
    links = []
    for index, block in enumerate(stream):
        link = serialize_link(block.value)
        if link and link["href"]:
            entry = {"label": link["label"], "href": link["href"]}
            if preview_field:
                entry["edit_path"] = f"{preview_field}.{block.id or 'new'}:{index}"
            links.append(entry)
    return links


def serialize_navbar(navbar, *, preview=False):
    """Use the same data shape for the published Navbar and unsaved previews."""
    return {
        "brand": navbar.brand,
        "sticky": navbar.sticky,
        "links": serialize_navigation_links(navbar.links, "links" if preview else None),
        "primary_action": next(iter(serialize_navigation_links(navbar.primary_action, "primary_action" if preview else None)), None),
        "locale_label": navbar.locale_label,
        "locale_links": serialize_navigation_links(navbar.locale_links, "locale_links" if preview else None),
    }


def serialize_footer(footer, *, preview=False):
    """Use the same data shape for the published Footer and unsaved previews."""
    return {
        "description": footer.description,
        "email": footer.email,
        "phone": footer.phone,
        "address": footer.address,
        "explore_links": serialize_navigation_links(footer.explore_links, "explore_links" if preview else None),
        "topic_links": serialize_navigation_links(footer.topic_links, "topic_links" if preview else None),
        "social_links": serialize_navigation_links(footer.social_links, "social_links" if preview else None),
        "legal_links": serialize_navigation_links(footer.legal_links, "legal_links" if preview else None),
    }


def serialize_embed(value):
    """Embed URL plus the provider's HTML when it can be fetched (it is cached by Wagtail)."""
    if value is None:
        return None
    data = {"url": value.url, "html": None, "width": None, "height": None, "title": ""}
    try:
        embed = get_embed(value.url)
    except Exception:  # noqa: BLE001 - provider down, unknown URL, offline: fall back to the plain URL
        return data
    data.update(html=embed.html, width=embed.width, height=embed.height, title=embed.title or "")
    return data


def serialize_category(page):
    """{value, label} of an article's category, or None when it has none."""
    value = getattr(page, "category", "")
    if not value:
        return None
    return {"value": value, "label": page.get_category_display()}


def page_image(page):
    """The page's main image: its hero image, else its social image."""
    return getattr(page, "hero_image", None) or getattr(page, "og_image", None)


def reading_minutes(page):
    """Estimated reading time of a page's intro and text blocks, at least 1 minute."""
    from django.utils.html import strip_tags

    texts = [getattr(page, "intro", "") or ""]
    for child in getattr(page, "body", []) or []:
        if child.block_type == "rich_text":
            texts.append(strip_tags(child.value.source))
        elif child.block_type == "quote":
            texts.append(child.value["quote"])
    words = sum(len(text.split()) for text in texts)
    return max(1, round(words / WORDS_PER_MINUTE))


def serialize_breadcrumbs(page):
    """Trail from the site's Home page to this page as [{title, path}].

    An article inside an article listing (Guides, Tips, ...) ends with its category (linking to the filtered
    listing) instead of its own title, as in the design. The last item is the current one.
    """
    from cms.models import GuidesIndexPage

    ancestors = list(page.get_ancestors().filter(depth__gte=2).specific())
    crumbs = [{"title": ancestor.title, "path": page_path(ancestor)} for ancestor in ancestors]
    parent = ancestors[-1] if ancestors else None
    category = serialize_category(page)
    if category and isinstance(parent, GuidesIndexPage):
        crumbs.append({"title": category["label"], "path": f"{page_path(parent)}?category={category['value']}"})
    else:
        crumbs.append({"title": page.title, "path": page_path(page)})
    return crumbs


def serialize_page_card(page):
    """The summary of a page used in cards and listings."""
    if page is None:
        return None
    page = page.specific
    return {
        "id": page.id,
        "type": page_type(page),
        "title": page.title,
        "path": page_path(page),
        "intro": getattr(page, "intro", "") or "",
        "category": serialize_category(page),
        "image": serialize_image(page_image(page), CARD_IMAGE),
        "updated": page.last_published_at.isoformat() if page.last_published_at else None,
    }


def resolve_latest_guides(count, exclude_ids=(), parent=None):
    """Newest live articles as cards, for Featured guides in "latest" mode.

    With a parent, only the articles directly below it; without one, articles from the whole site.
    """
    from cms.models import ArticlePage

    articles = ArticlePage.objects.live().public().exclude(id__in=list(exclude_ids))
    if parent is not None:
        articles = articles.child_of(parent)
    articles = articles.order_by("-first_published_at", "-id")[:count]
    return [serialize_page_card(article) for article in articles]


def serialize_value(block, value):
    """Serialize one block value, recursing through structs and lists by block type."""
    # Order matters: LinkBlock and ImageBlock are StructBlocks with their own output.
    if isinstance(block, LinkBlock):
        return serialize_link(value)
    if isinstance(block, ImageBlock):
        if value is None:
            return None
        alt = "" if getattr(value, "decorative", False) else value.contextual_alt_text
        return serialize_image(value, CONTENT_IMAGE, alt=alt)
    if isinstance(block, blocks.StructBlock):
        return {name: serialize_value(child, value.get(name)) for name, child in block.child_blocks.items()}
    if isinstance(block, blocks.ListBlock):
        items = (serialize_value(block.child_block, item) for item in value)
        return [item for item in items if item is not None]
    if isinstance(block, ImageChooserBlock):
        return serialize_image(value, CONTENT_IMAGE)
    if isinstance(block, blocks.PageChooserBlock):
        return serialize_page_card(value) if value is not None and value.live else None
    if isinstance(block, blocks.RichTextBlock):
        return expand_db_html(value.source)
    if isinstance(block, EmbedBlock):
        return serialize_embed(value)
    return value


def latest_guides_source(value, page=None):
    """Which page's articles a Featured guides block in "latest" mode lists.

    None means articles from the whole site; False means nothing to show (the page isn't saved
    yet, or the chosen page is missing or unpublished). Blocks saved before "From" existed list
    the whole site.
    """
    source = value.get("source") or "all"
    if source == "page":
        return page if page is not None and page.id is not None else False
    if source == "chosen":
        chosen = value.get("source_page")
        return chosen if chosen is not None and chosen.live else False
    return None


def serialize_body(stream_value, page=None):
    """A StreamField value as [{type, id, value}], with "latest" featured guides filled in.

    page is the page the body belongs to, for Featured guides set to "This page's articles".
    """
    body = []
    for child in stream_value:
        value = serialize_value(child.block, child.value)
        if child.block_type == "featured_guides" and child.value["mode"] == "latest":
            featured = child.value["featured_guide"]
            parent = latest_guides_source(child.value, page)
            value["guides"] = (
                []
                if parent is False
                else resolve_latest_guides(
                    child.value["count"], exclude_ids=[featured.id] if featured else [], parent=parent
                )
            )
        body.append({"type": child.block_type, "id": child.id, "value": value})
    return body


def serialize_page(page):
    """Everything the frontend needs to render one page and its SEO tags."""
    page = page.specific
    og_image = getattr(page, "og_image", None)
    social = serialize_image(og_image, SOCIAL_IMAGE)
    data = serialize_page_card(page)
    is_article = page_type(page) == "article"
    data.update(
        hero_image=serialize_image(page_image(page), CONTENT_IMAGE),
        hero_caption=getattr(page, "hero_caption", "") or "",
        reading_minutes=reading_minutes(page) if is_article else None,
        breadcrumbs=serialize_breadcrumbs(page),
        body=serialize_body(page.body, page=page) if hasattr(page, "body") else [],
        seo={
            "title": page.seo_title or page.title,
            "description": page.search_description or "",
            "canonical": getattr(page, "canonical_url", "") or None,
            "noindex": bool(getattr(page, "noindex", False)),
            "og_image": social["url"] if social else None,
        },
    )
    return data
