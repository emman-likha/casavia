import pytest
from wagtail.images.models import Image
from wagtail.images.tests.utils import get_test_image_file

from cms.serializers import page_image


@pytest.mark.django_db
def test_prefers_the_hero_image(make_article, image):
    social = Image.objects.create(title="Social", file=get_test_image_file())
    article = make_article()
    article.hero_image, article.og_image = image, social
    assert page_image(article) == image


@pytest.mark.django_db
def test_falls_back_to_the_social_image(make_article, image):
    article = make_article()
    article.og_image = image
    assert page_image(article) == image


@pytest.mark.django_db
def test_none_without_images(make_article, home_page):
    assert page_image(make_article()) is None
    assert page_image(home_page.specific) is None
