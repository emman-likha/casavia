from wagtail.admin.panels import FieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail_headless_preview.models import HeadlessPreviewMixin

from cms.blocks import PAGE_BLOCKS


class HomePage(HeadlessPreviewMixin, Page):
    body = StreamField(PAGE_BLOCKS, blank=True)

    content_panels = Page.content_panels + [FieldPanel("body")]
