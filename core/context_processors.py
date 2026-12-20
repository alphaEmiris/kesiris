import re

from pages.models import CustomPage
from products.models import Product
from services.models import Service

from .models import SiteSettings


def site_settings(request):
    """
    Injecte la configuration globale du site ainsi que les listes
    dynamiques partagees par le header (dropdown produits) et le footer
    (produits mis en avant, services mis en avant, pages CMS publiees).
    """
    settings = SiteSettings.objects.order_by("-updated_at").first()

    whatsapp_phone = ""
    if settings and settings.phone:
        whatsapp_phone = re.sub(r"\D", "", settings.phone)

    nav_products = (
        Product.objects
        .filter(is_active=True)
        .order_by("order", "name")[:5]
    )

    footer_products = (
        Product.objects
        .filter(is_active=True, is_featured=True)
        .order_by("order", "name")[:5]
    )

    footer_services = (
        Service.objects
        .filter(is_active=True, is_featured=True)
        .order_by("order", "name")[:5]
    )

    footer_pages = (
        CustomPage.objects
        .filter(is_published=True)
        .order_by("title")
    )

    return {
        "site_settings": settings,
        "whatsapp_phone": whatsapp_phone,
        "nav_products": nav_products,
        "footer_products": footer_products,
        "footer_services": footer_services,
        "footer_pages": footer_pages,
    }
