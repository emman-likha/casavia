import pytest
from django.contrib.auth.models import Permission

from cms.models import Navbar
from cms.wagtail_hooks import register_navigators_menu


@pytest.mark.django_db
def test_navigators_menu_opens_both_wagtail_editors(admin_client, admin_user, rf):
    request = rf.get("/admin/")
    request.user = admin_user
    submenu = register_navigators_menu()
    assert submenu.label == "Navigators"

    items = submenu.menu.menu_items_for_request(request)
    assert [item.label for item in items] == ["Navbar", "Footer"]
    for item in items:
        response = admin_client.get(item.url, follow=True)
        assert response.status_code == 200
        assert response.context["form"].instance._meta.verbose_name == item.label

    navbar_url = admin_client.get(items[0].url)["Location"]
    saved = admin_client.post(
        navbar_url,
        {"brand": "Casavia Global", "locale_label": "English", "links-count": 0,
         "primary_action-count": 0, "locale_links-count": 0},
    )
    assert saved.status_code == 302
    assert Navbar.load().brand == "Casavia Global"


@pytest.mark.django_db
def test_navigators_respects_individual_setting_permissions(django_user_model, rf):
    user = django_user_model.objects.create_user(username="editor")
    request = rf.get("/admin/")
    request.user = user
    submenu = register_navigators_menu()
    assert not submenu.is_shown(request)

    user.user_permissions.add(Permission.objects.get(content_type__app_label="cms", codename="change_footer"))
    request.user = django_user_model.objects.get(pk=user.pk)
    assert [item.label for item in submenu.menu.menu_items_for_request(request)] == ["Footer"]
