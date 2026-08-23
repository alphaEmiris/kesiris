from .models import SiteSettings


def site_settings(request):

    settings = (
        SiteSettings.objects
        .order_by("-updated_at")
        .first()
    )

    return {
        "site_settings": settings,
    }