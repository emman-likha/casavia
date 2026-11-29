from django.db import models
from wagtail.admin.panels import FieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail_headless_preview.models import HeadlessPreviewMixin

from cms.blocks import PAGE_BLOCKS


class SeoFields(models.Model):
    canonical_url = models.URLField(blank=True)
    og_image = models.ForeignKey("wagtailimages.Image", null=True, blank=True,
                                 on_delete=models.SET_NULL, related_name="+")
    noindex = models.BooleanField(default=False, help_text="Hide this page from search engines")

    class Meta:
        abstract = True

class ArticlePage(HeadlessPreviewMixin, SeoFields, Page):
    intro = models.CharField(max_length=300, blank=True)
    body = StreamField(PAGE_BLOCKS, blank=True)

    content_panels = Page.content_panels + [FieldPanel("intro"), FieldPanel("body")]
    promote_panels = Page.promote_panels + [
        FieldPanel("canonical_url"), FieldPanel("og_image"), FieldPanel("noindex"),
    ]
