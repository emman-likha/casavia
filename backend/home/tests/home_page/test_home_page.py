from django.test import override_settings
from wagtail.models import Page, Site
from wagtail.test.utils import WagtailPageTestCase

from home.models import HomePage


class HomeSetUpTests(WagtailPageTestCase):
    """
    Tests for basic page structure setup and HomePage creation.
    """

    def test_root_create(self):
        root_page = Page.objects.get(pk=1)
        self.assertIsNotNone(root_page)

    def test_homepage_create(self):
        root_page = Page.objects.get(pk=1)
        homepage = HomePage(title="Home")
        root_page.add_child(instance=homepage)
        self.assertTrue(HomePage.objects.filter(title="Home").exists())


class HomeTests(WagtailPageTestCase):
    """
    Tests for homepage functionality and rendering.
    """

    def setUp(self):
        """
        Create a homepage instance for testing.
        """
        root_page = Page.get_first_root_node()
        Site.objects.create(hostname="testsite", root_page=root_page, is_default_site=True)
        self.homepage = HomePage(title="Home")
        root_page.add_child(instance=self.homepage)

    def test_homepage_is_renderable(self):
        self.assertPageIsRenderable(self.homepage)

    def test_homepage_template_used(self):
        response = self.client.get(self.homepage.url)
        self.assertTemplateUsed(response, "home/home_page.html")

    def test_homepage_body_accepts_blocks(self):
        self.homepage.body = [
            ("quote", {"quote": "Location matters.", "attribution": ""}),
            ("rich_text", "<h2>Buying</h2>"),
        ]
        self.homepage.save()
        self.homepage.refresh_from_db()
        self.assertEqual([block.block_type for block in self.homepage.body], ["quote", "rich_text"])

    def test_preview_panel_shows_the_frontend_preview_page(self):
        from django.test import RequestFactory

        response = self.homepage.serve_preview(RequestFactory().get("/admin/"), self.homepage.default_preview_mode)
        self.assertContains(response, "/cms-preview?content_type=home.homepage&amp;token=")

    def test_homepage_with_body_is_renderable(self):
        self.homepage.body = [("quote", {"quote": "Location matters.", "attribution": ""})]
        self.homepage.save_revision().publish()
        self.assertPageIsRenderable(self.homepage)

    @override_settings(GA4_MEASUREMENT_ID="G-TEST123")
    def test_ga4_tag_is_rendered_when_configured(self):
        response = self.client.get(self.homepage.url)

        self.assertContains(
            response,
            "https://www.googletagmanager.com/gtm.js?id=G-TEST123",
        )

    @override_settings(GA4_MEASUREMENT_ID="")
    def test_ga4_tag_is_omitted_when_not_configured(self):
        response = self.client.get(self.homepage.url)

        self.assertNotContains(response, "www.googletagmanager.com")
