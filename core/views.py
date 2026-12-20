from django.shortcuts import render

from brands.models import Brand
from products.models import Product
from services.models import Service


def home(request):
    """Page d'accueil portail de l'écosystème Kesiris."""

    featured_brands = (
        Brand.objects
        .filter(
            is_active=True,
            is_featured=True,
        )
        .select_related("category")
        .order_by("order", "name")
    )

    featured_services = (
        Service.objects
        .filter(
            is_active=True,
            is_featured=True,
        )
        .select_related(
            "category",
            "brand",
        )
        .order_by("order", "name")
    )

    featured_products = (
        Product.objects
        .filter(
            is_active=True,
            is_featured=True,
        )
        .select_related(
            "category",
            "brand",
        )
        .order_by("order", "name")
    )

    context = {
        "page_title": "Kesiris — L'écosystème numérique pour les entreprises africaines",
        "featured_brands": featured_brands,
        "featured_services": featured_services,
        "featured_products": featured_products,
        # Réutilise les querysets déjà évalués dans la page pour éviter les requêtes dupliquées dans le footer
        "footer_products": featured_products,
        "footer_services": featured_services,
    }

    return render(
        request,
        "core/home.html",
        context,
    )
