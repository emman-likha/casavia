from unittest.mock import patch

import pytest

from cms.models import Footer, Navbar
from cms.signals import on_navigation_change


@pytest.mark.django_db
@pytest.mark.parametrize("model", [Navbar, Footer])
def test_committed_navigation_changes_queue_frontend_refresh(model, django_capture_on_commit_callbacks):
    with patch("cms.signals.revalidate_frontend.delay") as delay:
        with django_capture_on_commit_callbacks(execute=True):
            model.objects.create()
            delay.assert_not_called()
        delay.assert_called_once()


def test_raw_fixture_load_does_not_queue_revalidation():
    with patch("cms.signals.transaction.on_commit") as on_commit:
        on_navigation_change(Navbar, Navbar(), raw=True)

    on_commit.assert_not_called()
