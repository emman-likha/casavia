from unittest.mock import patch

import pytest

from config.sentry import TRACES_SAMPLE_RATE, init_sentry

DSN = "https://public@o0.ingest.sentry.io/0"


@pytest.fixture
def sdk_init():
    # Never start the real SDK in tests: it would patch Django globally and try to send events.
    with patch("config.sentry.sentry_sdk.init") as mock_init:
        yield mock_init


def test_starts_sentry_when_dsn_is_set(sdk_init):
    assert init_sentry(DSN, environment="production", release="abc123") is True

    sdk_init.assert_called_once_with(
        dsn=DSN,
        environment="production",
        release="abc123",
        traces_sample_rate=TRACES_SAMPLE_RATE,
        send_default_pii=False,
    )


@pytest.mark.parametrize("dsn", [None, "", "   "])
def test_does_nothing_without_dsn(sdk_init, dsn):
    assert init_sentry(dsn, environment="production") is False

    sdk_init.assert_not_called()


def test_trims_whitespace_around_dsn(sdk_init):
    init_sentry(f"  {DSN}\n")

    assert sdk_init.call_args.kwargs["dsn"] == DSN


@pytest.mark.parametrize("environment", [None, "", "  "])
def test_defaults_environment_to_development(sdk_init, environment):
    init_sentry(DSN, environment=environment)

    assert sdk_init.call_args.kwargs["environment"] == "development"


@pytest.mark.parametrize("release", [None, "", "  "])
def test_leaves_release_unset_when_missing(sdk_init, release):
    init_sentry(DSN, release=release)

    assert sdk_init.call_args.kwargs["release"] is None


def test_never_sends_personal_data(sdk_init):
    init_sentry(DSN)

    assert sdk_init.call_args.kwargs["send_default_pii"] is False


def test_keeps_traces_sample_rate_within_free_quota():
    assert 0 < TRACES_SAMPLE_RATE <= 0.2
