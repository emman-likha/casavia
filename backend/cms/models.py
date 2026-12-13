from django.db import models
from wagtail.admin import widgets
from wagtail.admin.panels import FieldPanel
from wagtail.contrib.settings.models import BaseGenericSetting, register_setting
from wagtail.fields import StreamField
from wagtail.models import Page, PreviewableMixin
from wagtail_headless_preview.models import HeadlessPreviewMixin

from cms.blocks import PAGE_BLOCKS, NavigationLinkBlock
from cms.navigation_previews import serve_navigation_preview
from cms.serializers import serialize_footer, serialize_navbar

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


DEFAULT_NAV_LINKS = (
    ("link", {"label": "Guides", "url": "/guides"}),
    ("link", {"label": "Destinations", "url": "/guides?category=destinations"}),
    ("link", {"label": "About", "url": "/#about"}),
    ("link", {"label": "Contact", "url": "/#contact"}),
)
DEFAULT_TOPIC_LINKS = tuple(
    ("link", {"label": label, "url": f"/guides?category={value}"})
    for value, label in CATEGORY_CHOICES
    if value != "destinations"
)


@register_setting(icon="list-ul", order=0)
class Navbar(PreviewableMixin, BaseGenericSetting):
    brand = models.CharField(max_length=80, default="Casavia")
    sticky = models.BooleanField(
        default=False,
        verbose_name="Sticky navbar",
        help_text="Keep the navbar at the top of the screen while visitors scroll.",
    )
    links = StreamField([("link", NavigationLinkBlock())], default=DEFAULT_NAV_LINKS, blank=True)
    primary_action = StreamField(
        [("link", NavigationLinkBlock())],
        default=(("link", {"label": "Get in touch", "url": "/#contact"}),),
        blank=True,
        max_num=1,
    )
    locale_label = models.CharField(max_length=100, default="EN · International", verbose_name="Current language and region")
    locale_links = StreamField(
        [("link", NavigationLinkBlock())], blank=True, verbose_name="Other languages and regions",
    )

    panels = [
        FieldPanel("brand"),
        FieldPanel("sticky", widget=getattr(widgets, "SwitchInput", None)),
        FieldPanel("links"),
        FieldPanel("primary_action"),
        FieldPanel("locale_label"),
        FieldPanel("locale_links"),
    ]

    class Meta:
        verbose_name = "Navbar"

    def serve_preview(self, request, mode_name):
        return serve_navigation_preview(request, self, serialize_navbar(self, preview=True))


@register_setting(icon="list-ul", order=1)
class Footer(PreviewableMixin, BaseGenericSetting):
    description = models.TextField(
        blank=True, default="Property guides and local insight for buyers, sellers, renters and investors around the world.",
    )
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=60, blank=True)
    address = models.TextField(blank=True)
    explore_links = StreamField([("link", NavigationLinkBlock())], default=DEFAULT_NAV_LINKS, blank=True)
    topic_links = StreamField([("link", NavigationLinkBlock())], default=DEFAULT_TOPIC_LINKS, blank=True)
    social_links = StreamField([("link", NavigationLinkBlock())], blank=True)
    legal_links = StreamField([("link", NavigationLinkBlock())], blank=True)

    class Meta:
        verbose_name = "Footer"

    def serve_preview(self, request, mode_name):
        return serve_navigation_preview(request, self, serialize_footer(self, preview=True))
