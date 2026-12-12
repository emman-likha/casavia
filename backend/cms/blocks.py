"""Reusable StreamField blocks shared by every page type (see PAGE_BLOCKS)."""

from django.core.exceptions import ValidationError
from wagtail import blocks
from wagtail.embeds.blocks import EmbedBlock
from wagtail.images.blocks import ImageBlock, ImageChooserBlock

LINK_MISSING_TARGET = "Choose a page or enter a URL."
LINK_BOTH_TARGETS = "Choose a page or enter a URL, not both."

# No "h1": the page title is the only H1 on a page.
RICH_TEXT_FEATURES = ["h2", "h3", "h4", "bold", "italic", "link", "ol", "ul", "hr"]


class LinkBlock(blocks.StructBlock):
    """A labelled link to either an internal page or an external URL."""

    label = blocks.CharBlock()
    page = blocks.PageChooserBlock(required=False)
    url = blocks.URLBlock(required=False, label="URL")

    class Meta:
        icon = "link"
        # StructBlock.required is always False, so the flag lives on Meta:
        # LinkBlock(required=False) allows the whole link to be left blank.
        required = True

    def clean(self, value):
        if not self.meta.required and not (value["label"] or value["page"] or value["url"]):
            return value
        value = super().clean(value)
        has_page, has_url = bool(value["page"]), bool(value["url"])
        if has_page and has_url:
            message = LINK_BOTH_TARGETS
        elif not has_page and not has_url and not self.is_deferred_validation:
            # A missing target is a "required" check, so "Save draft" may skip it.
            message = LINK_MISSING_TARGET
        else:
            return value
        raise blocks.StructBlockValidationError(
            block_errors={"page": ValidationError(message), "url": ValidationError(message)}
        )


class NavigationLinkBlock(LinkBlock):
    """Accept an internal path with a query or fragment as well as a page or web URL."""

    url = blocks.RegexBlock(
        r"\A(?:/(?!/)[^\s\\]*|https?://[^/\s\\?#]+[^\s\\]*)\Z",
        required=False,
        max_length=2048,
        label="URL or site path",
        help_text="For example /guides?category=buying or https://example.com.",
    )


# --- Article content -------------------------------------------------------


class CaptionedImageBlock(blocks.StructBlock):
    """An inline image with required alt text (or marked decorative) and an optional caption."""

    image = ImageBlock()
    caption = blocks.CharBlock(required=False)

    class Meta:
        icon = "image"


class VideoBlock(blocks.StructBlock):
    """An embedded video (YouTube, Vimeo, ...) with an optional caption."""

    video = EmbedBlock()
    caption = blocks.CharBlock(required=False)

    class Meta:
        icon = "media"


class QuoteBlock(blocks.StructBlock):
    quote = blocks.TextBlock()
    attribution = blocks.CharBlock(required=False)

    class Meta:
        icon = "openquote"


# --- Sections ----------------------------------------------------------------

ARTICLE_PAGE = "cms.ArticlePage"


class HeroBlock(blocks.StructBlock):
    eyebrow = blocks.CharBlock(max_length=60, required=False, help_text="Small label above the headline")
    image = ImageChooserBlock()
    headline = blocks.CharBlock(max_length=120)
    headline_emphasis = blocks.CharBlock(
        max_length=80,
        required=False,
        help_text="Shown after the headline in italic accent colour, as part of the same heading",
    )
    value_proposition = blocks.CharBlock(max_length=200, required=False)
    primary_cta = LinkBlock()
    secondary_cta = LinkBlock(required=False)

    class Meta:
        icon = "pick"


class FeaturedGuidesBlock(blocks.StructBlock):
    heading = blocks.CharBlock()
    featured_guide = blocks.PageChooserBlock(page_type=ARTICLE_PAGE, required=False)
    mode = blocks.ChoiceBlock(
        choices=[("latest", "Latest guides"), ("manual", "Hand-picked")],
        default="latest",
    )
    source = blocks.ChoiceBlock(
        choices=[
            ("all", "All articles"),
            ("page", "This page's articles"),
            ("chosen", "Articles of a chosen page"),
        ],
        default="all",
        label="From",
        help_text="Used when mode is Latest guides",
    )
    source_page = blocks.PageChooserBlock(
        required=False, help_text="Used when From is Articles of a chosen page (an article listing such as Guides)"
    )
    guides = blocks.ListBlock(
        blocks.PageChooserBlock(page_type=ARTICLE_PAGE),
        required=False,
        help_text="Used when mode is Hand-picked",
    )
    count = blocks.IntegerBlock(min_value=1, max_value=12, default=6, help_text="Used when mode is Latest guides")
    view_all = LinkBlock(required=False)

    class Meta:
        icon = "doc-full"

    def clean(self, value):
        value = super().clean(value)
        if self.is_deferred_validation:
            return value
        if value["mode"] == "manual" and not value["guides"]:
            raise blocks.StructBlockValidationError(
                block_errors={"guides": ValidationError("Pick at least one guide, or switch to Latest guides.")}
            )
        if value["mode"] == "latest" and value["source"] == "chosen" and not value["source_page"]:
            raise blocks.StructBlockValidationError(
                block_errors={"source_page": ValidationError("Choose a page, or switch From to another option.")}
            )
        return value


class ValuePointBlock(blocks.StructBlock):
    icon = ImageChooserBlock(required=False)
    title = blocks.CharBlock()
    text = blocks.TextBlock(max_length=300)


class ValuePointsBlock(blocks.StructBlock):
    heading = blocks.CharBlock()
    intro = blocks.TextBlock(required=False)
    items = blocks.ListBlock(ValuePointBlock(), min_num=2, max_num=4)

    class Meta:
        icon = "list-ul"


class CtaBandBlock(blocks.StructBlock):
    variant = blocks.ChoiceBlock(
        choices=[("enquiry", "Enquiry"), ("newsletter", "Newsletter")],
        default="enquiry",
    )
    eyebrow = blocks.CharBlock(max_length=60, required=False)
    heading = blocks.CharBlock()
    text = blocks.TextBlock(required=False)
    button_label = blocks.CharBlock()
    button_link = LinkBlock(required=False, help_text="Required for Enquiry")
    note = blocks.TextBlock(max_length=300, required=False, help_text="Small text under the button or form")
    note_link = LinkBlock(required=False)

    class Meta:
        icon = "mail"

    def clean(self, value):
        value = super().clean(value)
        link = value["button_link"]
        if not self.is_deferred_validation and value["variant"] == "enquiry" and not (link["page"] or link["url"]):
            raise blocks.StructBlockValidationError(
                block_errors={"button_link": ValidationError("An enquiry band needs a button link.")}
            )
        return value


class RelatedGuidesBlock(blocks.StructBlock):
    heading = blocks.CharBlock(default="Related guides")
    guides = blocks.ListBlock(blocks.PageChooserBlock(page_type=ARTICLE_PAGE), min_num=1, max_num=3)

    class Meta:
        icon = "doc-full-inverse"


class EnquiryFormBlock(blocks.StructBlock):
    """Editable copy only: the form fields (name, email, phone, message) are fixed in the frontend."""

    heading = blocks.CharBlock()
    intro = blocks.TextBlock(required=False)
    success_message = blocks.CharBlock(default="Thanks, we'll be in touch soon.")

    class Meta:
        icon = "form"


# --- The shared list used by every page's body ---------------------------------

PAGE_BLOCKS = [
    ("hero", HeroBlock()),
    ("featured_guides", FeaturedGuidesBlock()),
    ("value_points", ValuePointsBlock()),
    ("cta_band", CtaBandBlock()),
    ("related_guides", RelatedGuidesBlock()),
    ("enquiry_form", EnquiryFormBlock()),
    ("rich_text", blocks.RichTextBlock(features=RICH_TEXT_FEATURES)),
    ("image", CaptionedImageBlock()),
    ("video", VideoBlock()),
    ("quote", QuoteBlock()),
]
