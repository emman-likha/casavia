from django.conf import settings


def analytics(request):
    """Expose the optional GA4 Measurement ID to every rendered template."""
    return {"ga4_measurement_id": settings.GA4_MEASUREMENT_ID}
