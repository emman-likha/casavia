from unittest.mock import patch

import pytest


@pytest.mark.django_db(transaction=True, serialized_rollback=True)
def test_publishing_queues_a_revalidation(publish_article):
    with patch("cms.signals.revalidate_frontend.delay") as delay:
        publish_article("Renting")
    delay.assert_called_once_with()


@pytest.mark.django_db(transaction=True, serialized_rollback=True)
def test_unpublishing_queues_a_revalidation(publish_article):
    article = publish_article("Renting")
    with patch("cms.signals.revalidate_frontend.delay") as delay:
        article.unpublish()
    delay.assert_called_once_with()


@pytest.mark.django_db(transaction=True, serialized_rollback=True)
def test_deleting_a_live_page_queues_a_revalidation(publish_article):
    article = publish_article("Renting")
    with patch("cms.signals.revalidate_frontend.delay") as delay:
        article.delete()
    delay.assert_called()


@pytest.mark.django_db(transaction=True, serialized_rollback=True)
def test_moving_a_page_queues_a_revalidation(publish_article):
    parent = publish_article("Guides")
    article = publish_article("Renting")
    with patch("cms.signals.revalidate_frontend.delay") as delay:
        article.move(parent, pos="last-child")
    delay.assert_called()


@pytest.mark.django_db(transaction=True, serialized_rollback=True)
def test_broker_down_does_not_break_publishing(publish_article):
    with patch("cms.signals.revalidate_frontend.delay", side_effect=ConnectionError("redis down")):
        article = publish_article("Renting")
    assert article.live
