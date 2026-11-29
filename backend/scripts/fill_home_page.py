"""Fill the Wagtail Home page with the content from the Claude Design home mockup.

A one-off helper, not a seeder: it only changes the existing Home page, never runs on its
own, and creates nothing else except one placeholder image (reused on later runs).
Each run is a new page revision, so earlier content stays in the page's History in Wagtail.

Run it inside the backend container:

    docker compose exec backend python scripts/fill_home_page.py            # publish
    docker compose exec backend python scripts/fill_home_page.py --draft    # save as draft only
"""

import argparse
import os
import sys
from io import BytesIO
from pathlib import Path

PLACEHOLDER_TITLE = "Casavia placeholder (replace me)"
PLACEHOLDER_SIZE = (1600, 900)

SEO_TITLE = "Property guides for buyers, sellers, renters and investors"
SEO_DESCRIPTION = (
    "Clear, independent guides to buying, selling, renting and investing in the world's best-loved cities."
)


def get_or_create_placeholder_image():
    """A warm gradient labelled "Casavia" (made with Pillow, so no licensing questions)."""
    from django.core.files.images import ImageFile
    from PIL import Image as PILImage
    from PIL import ImageDraw, ImageFont
    from wagtail.images.models import Image

    existing = Image.objects.filter(title=PLACEHOLDER_TITLE).first()
    if existing:
        return existing

    width, height = PLACEHOLDER_SIZE
    top, bottom = (241, 223, 201), (201, 143, 102)  # warm sand to terracotta, from the design
    canvas = PILImage.new("RGB", PLACEHOLDER_SIZE)
    draw = ImageDraw.Draw(canvas)
    for y in range(height):
        t = y / (height - 1)
        draw.line([(0, y), (width, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bottom, strict=True)))
    # Simple building silhouettes, like the mockup's placeholder art.
    draw.rectangle([160, 340, 640, height], fill=(176, 132, 98))
    draw.rectangle([1000, 500, 1600, height], fill=(229, 200, 170))
    font = ImageFont.load_default(size=120)
    draw.text((width / 2, height / 2), "Casavia", fill=(255, 255, 255), font=font, anchor="mm")

    buffer = BytesIO()
    canvas.save(buffer, format="PNG")
    return Image.objects.create(
        title=PLACEHOLDER_TITLE,
        file=ImageFile(BytesIO(buffer.getvalue()), name="casavia-placeholder.png"),
    )


def _link(label, url):
    return {"label": label, "page": None, "url": url}


def build_home_body(image, site_url):
    """The Home body as raw StreamField data, copied from docs/design (Home · desktop mockup)."""
    site = site_url.rstrip("/")
    no_link = _link("", "")
    return [
        {
            "type": "hero",
            "value": {
                "eyebrow": "Property, explained properly",
                "image": image.id,
                "headline": "Find a place to call home,",
                "headline_emphasis": "wherever the world takes you.",
                "value_proposition": (
                    "Clear, independent guides to buying, selling, renting and investing "
                    "in the world's best-loved cities."
                ),
                "primary_cta": _link("Explore guides", f"{site}/guides"),
                "secondary_cta": _link("Destinations", f"{site}/destinations"),
            },
        },
        {
            "type": "featured_guides",
            "value": {
                "heading": "Latest guides",
                "featured_guide": None,
                "mode": "latest",
                "guides": [],
                "count": 6,
                "view_all": _link("View all guides", f"{site}/guides"),
            },
        },
        {
            "type": "value_points",
            "value": {
                "heading": "Why Casavia",
                "intro": "",
                "items": [
                    {
                        "icon": None,
                        "title": "Local knowledge, global view",
                        "text": (
                            "City and neighbourhood insight from people who know the streets, "
                            "compared on the same yardsticks in every country."
                        ),
                    },
                    {
                        "icon": None,
                        "title": "Plain-language guidance",
                        "text": (
                            "Legal steps, taxes and fees explained without jargon, "
                            "and refreshed whenever the rules change."
                        ),
                    },
                    {
                        "icon": None,
                        "title": "Independent, honest advice",
                        "text": "We lay out the trade-offs as well as the upsides, so you can decide with confidence.",
                    },
                ],
            },
        },
        {
            "type": "cta_band",
            "value": {
                "variant": "newsletter",
                "eyebrow": "Talk to us",
                "heading": "Thinking about your next move?",
                "text": (
                    "Tell us where you're headed and we'll point you to the right guide, "
                    "or the right person, in your language."
                ),
                "button_label": "Get the guide digest",
                "button_link": no_link,
                "note": "One email a month, unsubscribe any time. Prefer to talk?",
                "note_link": _link("Send us an enquiry", f"{site}/contact"),
            },
        },
    ]


def fill_home_page(site_url, publish=True):
    """Put the design's content on the default site's Home page and publish it (or save a draft)."""
    from wagtail.models import Site

    from home.models import HomePage

    site = Site.objects.filter(is_default_site=True).first()
    if site is None:
        raise SystemExit("No default Wagtail site. Run `make migrate` first.")
    home = site.root_page.specific
    if not isinstance(home, HomePage):
        raise SystemExit(f"The site root is a {type(home).__name__}, not a HomePage.")

    image = get_or_create_placeholder_image()
    stream_block = HomePage._meta.get_field("body").stream_block
    # Same validation as pressing Publish in the admin; raises if any field is invalid.
    home.body = stream_block.clean(stream_block.to_python(build_home_body(image, site_url)))
    home.seo_title = SEO_TITLE
    home.search_description = SEO_DESCRIPTION

    revision = home.save_revision()
    if publish:
        revision.publish()
    return home


def main(argv=None):
    parser = argparse.ArgumentParser(description="Fill the Home page with the design mockup content.")
    parser.add_argument("--draft", action="store_true", help="save a draft instead of publishing")
    parser.add_argument(
        "--site-url",
        default=os.environ.get("NEXT_PUBLIC_SITE_URL", "http://localhost:3000"),
        help="public site URL used for the buttons' links (default: NEXT_PUBLIC_SITE_URL)",
    )
    args = parser.parse_args(argv)

    home = fill_home_page(args.site_url, publish=not args.draft)
    state = "Saved a draft of" if args.draft else "Published"
    print(f"{state} the Home page (id {home.id}) with {len(home.body)} blocks.")
    print(f"Replace the placeholder image in Wagtail: Images > '{PLACEHOLDER_TITLE}'.")


if __name__ == "__main__":
    # Running as a file: make the backend importable and load Django like manage.py does.
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")
    import django

    django.setup()
    main()
