from django.db import models
from wagtail.admin.panels import FieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail_headless_preview.models import HeadlessPreviewMixin

from cms.blocks import PAGE_BLOCKS

# The guide topics on cards, filter chips and in the footer (Claude Design mockup).
CATEGORY_CHOICES = [
    ("buying", "Buying"),
    ("selling", "Selling"),
    ("renting", "Renting"),
    ("investing", "Investing"),
    ("destinations", "Destinations"),
]


class SeoFields(models.Model):
    canonical_url = models.URLField(blank=True)
    og_image = models.ForeignKey("wagtailimages.Image", null=True, blank=True,
                                 on_delete=models.SET_NULL, related_name="+")
    noindex = models.BooleanField(default=False, help_text="Hide this page from search engines")

    class Meta:
        abstract = True

class ArticlePage(HeadlessPreviewMixin, SeoFields, Page):
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, blank=True,
                                help_text="Topic shown on cards and used by the Guides filter")
    intro = models.CharField(max_length=300, blank=True)
    hero_image = models.ForeignKey("wagtailimages.Image", null=True, blank=True,
                                   on_delete=models.SET_NULL, related_name="+",
                                   help_text="Wide image under the title. Falls back to the social image.")
    hero_caption = models.CharField(max_length=250, blank=True)
    body = StreamField(PAGE_BLOCKS, blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("category"), FieldPanel("intro"), FieldPanel("hero_image"), FieldPanel("hero_caption"),
        FieldPanel("body"),
    ]
    promote_panels = Page.promote_panels + [
        FieldPanel("canonical_url"), FieldPanel("og_image"), FieldPanel("noindex"),
    ]

    # An article's folder is its parent listing page (its URL is /<listing>/<slug>); it holds no pages.
    parent_page_types = ["cms.GuidesIndexPage"]
    subpage_types = []


class GuidesIndexPage(HeadlessPreviewMixin, SeoFields, Page):
    """An article folder: a public listing (/guides, /tips, ...) of the articles directly below it,
    filterable by category and paginated (see cms.queries.guides_listing)."""

    intro = models.CharField(max_length=300, blank=True)
    body = StreamField(PAGE_BLOCKS, blank=True, help_text="Sections shown below the guide grid")

    content_panels = Page.content_panels + [FieldPanel("intro"), FieldPanel("body")]
    promote_panels = Page.promote_panels + [
        FieldPanel("canonical_url"), FieldPanel("og_image"), FieldPanel("noindex"),
    ]

    parent_page_types = ["home.HomePage"]
    subpage_types = ["cms.ArticlePage"]

    class Meta:
        verbose_name = "article listing"
