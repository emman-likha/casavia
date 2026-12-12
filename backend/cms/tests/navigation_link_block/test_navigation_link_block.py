import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import NavigationLinkBlock


@pytest.mark.parametrize("url", ["/guides?category=buying", "/#contact", "https://example.com/path"])
def test_accepts_site_paths_and_web_urls(url):
    block = NavigationLinkBlock()
    value = block.clean(block.to_python({"label": "Example", "url": url}))

    assert value["url"] == url


@pytest.mark.parametrize("url", ["", "//example.com", "/\\example.com", "javascript:alert(1)", "https://"])
def test_rejects_missing_or_unsupported_targets(url):
    block = NavigationLinkBlock()

    with pytest.raises(StructBlockValidationError):
        block.clean(block.to_python({"label": "Invalid", "url": url}))
