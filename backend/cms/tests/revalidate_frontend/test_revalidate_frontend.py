import json
from unittest.mock import MagicMock, patch

import pytest
from django.test import override_settings

from cms.tasks import revalidate_frontend


@override_settings(FRONTEND_INTERNAL_URL="http://frontend:3000", REVALIDATE_SECRET="s3cret")
def test_posts_to_frontend_with_secret():
    response = MagicMock(status=200)
    response.__enter__.return_value = response
    with patch("cms.tasks.urlopen", return_value=response) as urlopen:
        revalidate_frontend()
    request = urlopen.call_args.args[0]
    assert request.full_url == "http://frontend:3000/api/revalidate"
    assert request.get_method() == "POST"
    assert request.get_header("X-revalidate-secret") == "s3cret"
    assert json.loads(request.data) == {"tag": "cms"}


@override_settings(REVALIDATE_SECRET=None)
def test_skips_without_secret():
    with patch("cms.tasks.urlopen") as urlopen:
        revalidate_frontend()
    urlopen.assert_not_called()


@override_settings(FRONTEND_INTERNAL_URL="http://frontend:3000", REVALIDATE_SECRET="s3cret")
def test_network_error_is_raised_so_celery_retries():
    with patch("cms.tasks.urlopen", side_effect=OSError("down")):
        with pytest.raises(OSError):
            revalidate_frontend()
