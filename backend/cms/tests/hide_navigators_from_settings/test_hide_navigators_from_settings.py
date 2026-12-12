from wagtail.admin.menu import MenuItem
from wagtail.contrib.settings.registry import SettingMenuItem

from cms.models import Footer, Navbar
from cms.wagtail_hooks import hide_navigators_from_settings


def test_removes_navigation_items_from_settings_only(rf):
    site = MenuItem("Sites", "/admin/sites/")
    items = [site, SettingMenuItem(Navbar), SettingMenuItem(Footer)]

    hide_navigators_from_settings(rf.get("/admin/"), items)

    assert items == [site]
