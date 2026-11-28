import sentry_sdk

# Share of requests recorded as performance traces. Kept low to stay within Sentry's free quota.
TRACES_SAMPLE_RATE = 0.1


def init_sentry(dsn: str | None, environment: str | None = None, release: str | None = None) -> bool:
    """Start Sentry error reporting for Django and Celery.

    Does nothing and returns False when no DSN is configured (local development, CI, tests).
    The Django and Celery integrations turn on automatically when those packages are installed.
    """
    dsn = (dsn or "").strip()
    if not dsn:
        return False

    sentry_sdk.init(
        dsn=dsn,
        environment=(environment or "").strip() or "development",
        release=(release or "").strip() or None,
        traces_sample_rate=TRACES_SAMPLE_RATE,
        # Never send IP addresses, cookies or request bodies (visitors' chat questions).
        send_default_pii=False,
    )
    return True
