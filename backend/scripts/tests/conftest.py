import pytest
from wagtail.models import Site


@pytest.fixture
def home_page():
    """The Home page that Wagtail's initial migrations create as the default site root."""
    return Site.objects.get(is_default_site=True).root_page.specific
