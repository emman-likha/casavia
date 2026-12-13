"""Wagtail admin additions: the "Articles" menu.

Articles open a sidebar submenu, like Pages: "All articles", then one entry per article folder.
A folder is an article listing page (Guides, Tips, ...): an article's folder is its parent.
Editors manage listing pages and their articles from this menu.
"""

from django.db.models import Count, OuterRef, Subquery
from django.db.models.functions import Coalesce
from django.shortcuts import redirect
from django.templatetags.static import static
from django.urls import path, reverse
from django.utils.functional import cached_property
from django.utils.html import format_html
from django_filters import ModelChoiceFilter
from wagtail import hooks
from wagtail.admin.api.views import PagesAdminAPIViewSet
from wagtail.admin.menu import Menu, MenuItem, SubmenuMenuItem
from wagtail.admin.ui.tables import Column
from wagtail.admin.views.pages.listing import IndexView, PageFilterSet
from wagtail.admin.viewsets.pages import PageListingViewSet
from wagtail.admin.widgets.button import HeaderButton
from wagtail.contrib.settings.registry import SettingMenuItem
from wagtail.models import Site
from wagtail.permissions import page_permission_policy

from cms.models import ArticlePage, Footer, GuidesIndexPage, Navbar

ARTICLE_PAGE_TYPES = (GuidesIndexPage, ArticlePage)
NAVIGATION_SETTINGS = (Navbar, Footer)


def article_folders(user=None):
    """Every article listing (folder), annotated with ``article_count``, ordered by title.

    With a user, only the listings that user may explore in the admin.
    """
    articles_below = (
        ArticlePage.objects.filter(path__startswith=OuterRef("path"), depth=OuterRef("depth") + 1)
        .order_by()
        .values("depth")
        .annotate(n=Count("pk"))
        .values("n")
    )
    folders = GuidesIndexPage.objects.annotate(article_count=Coalesce(Subquery(articles_below), 0))
    if user is not None:
        folders = folders.filter(
            pk__in=page_permission_policy.explorable_instances(user).values_list("pk", flat=True)
        )
    return folders.order_by("title")


def article_list_url(folder=None):
    """The article listing, limited to one folder when given."""
    url = reverse("articles:index")
    return f"{url}?parent={folder.pk}" if folder else url


class ArticlesMenu(Menu):
    """The Articles submenu, built per request: All articles, each folder, New folder."""

    def menu_items_for_request(self, request):
        items = [MenuItem("All articles", article_list_url(), icon_name="list-ul", order=0)]
        for order, folder in enumerate(article_folders(request.user), start=1):
            items.append(
                MenuItem(folder.title, article_list_url(folder), name=f"article-folder-{folder.pk}",
                         icon_name="folder-open-inverse", order=order)
            )
        site = Site.objects.filter(is_default_site=True).first() or Site.objects.first()
        home = site.root_page.specific if site else None
        if (
            home is not None
            and GuidesIndexPage.can_create_at(home)
            and home.permissions_for_user(request.user).can_add_subpage()
        ):
            items.append(
                MenuItem("New folder", reverse("wagtailadmin_pages:add", args=("cms", "guidesindexpage", home.pk)),
                         icon_name="plus", order=len(items) + 1)
            )
        return items


class ArticlePageFilterSet(PageFilterSet):
    parent = ModelChoiceFilter(
        label="Folder",
        queryset=lambda request: article_folders(request.user if request else None),
        method="filter_parent",
    )

    class Meta:
        model = ArticlePage
        fields = ["category"]

    def filter_parent(self, queryset, name, value):
        return queryset.child_of(value) if value else queryset


class ArticleIndexView(IndexView):
    """The article table, for every article or (with ?parent=<id>) one folder's articles."""

    page_title = "Articles"

    @cached_property
    def folder(self):
        if self.filters and self.filters.is_valid():
            return self.filters.form.cleaned_data.get("parent")
        return None

    def get_page_subtitle(self):
        return self.folder.get_admin_display_title() if self.folder else "All articles"

    def get_breadcrumbs_items(self):
        return self.breadcrumbs_items + [
            {"url": article_list_url(), "label": "Articles"},
            {"url": "", "label": self.get_page_subtitle()},
        ]

    def get_add_url(self):
        # Inside a folder, "Add" creates the article right there instead of asking for a parent.
        if self.folder and self.folder.permissions_for_user(self.request.user).can_add_subpage():
            return reverse("wagtailadmin_pages:add", args=("cms", "articlepage", self.folder.pk))
        return super().get_add_url()

    @cached_property
    def header_buttons(self):
        # Offer a shortcut to edit the folder's own page from its article list.
        buttons = list(super().header_buttons)
        if self.folder and self.folder.permissions_for_user(self.request.user).can_edit():
            url = reverse("wagtailadmin_pages:edit", args=(self.folder.pk,))
            buttons.append(HeaderButton("Edit folder", url=url, icon_name="edit"))
        return buttons


class ArticlePageListingViewSet(PageListingViewSet):
    """The article table behind the Articles submenu (the submenu is registered below)."""

    model = ArticlePage
    name = "articles"
    icon = "doc-full"
    index_view_class = ArticleIndexView
    filterset_class = ArticlePageFilterSet
    columns = PageListingViewSet.columns + [
        Column("category", label="Category", accessor="get_category_display", sort_key="category"),
    ]

    def get_urlpatterns(self):
        return [
            path("", self.index_view, name="index"),
            path("results/", self.index_results_view, name="index_results"),
            path("choose_parent/", self.choose_parent_view, name="choose_parent"),
        ]


@hooks.register("register_admin_viewset")
def register_article_listing():
    return ArticlePageListingViewSet()


@hooks.register("register_admin_menu_item")
def register_articles_menu():
    return SubmenuMenuItem("Articles", ArticlesMenu(), name="articles", icon_name="doc-full", order=101)


@hooks.register("register_admin_menu_item")
def register_navigators_menu():
    menu = Menu(items=[SettingMenuItem(model, icon="list-ul", order=index) for index, model in enumerate(NAVIGATION_SETTINGS)])
    return SubmenuMenuItem("Navigators", menu, name="navigators", icon_name="site", order=102)


@hooks.register("register_admin_menu_item")
def register_preview_edit_mode():
    return MenuItem(
        "Edit mode",
        "#preview-edit-mode",
        icon_name="edit",
        attrs={"data-preview-edit-toggle": "", "role": "switch", "aria-checked": "false"},
        order=10000,
    )


@hooks.register("insert_editor_js")
def insert_rich_text_toolbar_defaults():
    return format_html('<script src="{}"></script>', static("js/rich-text-toolbar.js"))


@hooks.register("construct_settings_menu")
def hide_navigators_from_settings(request, menu_items):
    menu_items[:] = [item for item in menu_items if getattr(item, "model", None) not in NAVIGATION_SETTINGS]


@hooks.register("after_publish_page")
def redirect_listing_to_articles(request, page):
    """Open the folder's article list after publishing a Guides Index page."""
    if isinstance(page, GuidesIndexPage):
        return redirect(article_list_url(page))


@hooks.register("construct_explorer_page_queryset")
def hide_articles_from_explorer(parent_page, pages, request):
    """Hide article listings and individual articles from Pages."""
    return pages.not_type(*ARTICLE_PAGE_TYPES)


class ExplorerPagesAPIViewSet(PagesAdminAPIViewSet):
    def get_serializer_context(self):
        context = super().get_serializer_context()
        if self.request.GET.get("for_explorer"):
            # The sidebar uses the serialized child count to show the folder icon and arrow.
            context["base_queryset"] = context["base_queryset"].not_type(*ARTICLE_PAGE_TYPES)
        return context


@hooks.register("construct_admin_api")
def register_explorer_pages_endpoint(router):
    router.register_endpoint("pages", ExplorerPagesAPIViewSet)
