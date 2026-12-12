import logging

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver
from wagtail.signals import page_published, page_unpublished, post_page_move

from cms.models import Footer, Navbar
from cms.tasks import revalidate_frontend

logger = logging.getLogger(__name__)


def _queue_revalidation():
    try:
        revalidate_frontend.delay()
    except Exception:  # noqa: BLE001 - a broker outage must never block publishing
        logger.exception("Could not queue the frontend revalidation")


@receiver(page_published)
@receiver(page_unpublished)  # also fires when a live page is deleted
@receiver(post_page_move)  # a move changes the page's URL
def on_page_change(sender, instance, **kwargs):
    """Any of these can change several pages (cards, latest guides, links), so refresh all CMS data."""
    transaction.on_commit(_queue_revalidation)


@receiver(post_save, sender=Navbar)
@receiver(post_save, sender=Footer)
def on_navigation_change(sender, instance, raw, **kwargs):
    if not raw:
        transaction.on_commit(_queue_revalidation, using=kwargs.get("using"))
