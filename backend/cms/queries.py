"""Look up the pages the public site may show."""

from django.apps import apps
from django.core.signing import BadSignature
from wagtail.models import Page, Site
from wagtail_headless_preview.models import HeadlessPreviewMixin

# Preview links in the editor are refreshed on every change; older ones stop working.
PREVIEW_MAX_AGE = 60 * 60  # seconds


def _default_site():
    return Site.objects.filter(is_default_site=True).first() or Site.objects.first()


def site_pages():
    """Live, public pages of the default site, including its root (the Home page)."""
    site = _default_site()
    if site is None:
        return Page.objects.none()
    return Page.objects.live().public().descendant_of(site.root_page, inclusive=True)


def find_page(path):
    """The specific live page at a frontend path ("/", "/renting", "guides/lisbon/"), or None."""
    site = _default_site()
    if site is None:
        return None
    slugs = path.strip("/")
    url_path = site.root_page.url_path + (f"{slugs}/" if slugs else "")
    page = site_pages().filter(url_path=url_path).first()
    return page.specific if page else None


def find_preview_page(content_type, token):
    """The unsaved draft behind a preview token from Wagtail's preview panel, or None.

    content_type is "app_label.modelname" (e.g. "cms.articlepage"). The token is signed with
    SECRET_KEY and expires after PREVIEW_MAX_AGE, so drafts can't be read without a fresh link.
    """
    try:
        app_label, model_name = content_type.split(".")
        model = apps.get_model(app_label, model_name)
    except (ValueError, LookupError):
        return None
    if not issubclass(model, HeadlessPreviewMixin):
        return None
    try:
        model.get_preview_signer().unsign(token, max_age=PREVIEW_MAX_AGE)
        return model.get_page_from_preview_token(token)
    except BadSignature:  # also covers SignatureExpired
        return None
