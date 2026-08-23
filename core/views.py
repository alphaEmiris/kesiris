from django.shortcuts import render

# Create your views here.

from brands.models import Brand
from services.models import Service
from products.models import Product


def home(request):

    featured_brands = (
        Brand.objects
        .filter(
            is_active=True,
            is_featured=True
        )
        .select_related("category")
        .order_by("order", "name")
    )

    featured_services = (
        Service.objects
        .filter(
            is_active=True,
            is_featured=True
        )
        .select_related(
            "category",
            "brand"
        )
        .order_by("order", "name")
    )

    featured_products = (
        Product.objects
        .filter(
            is_active=True,
            is_featured=True
        )
        .select_related(
            "category",
            "brand"
        )
        .order_by("order", "name")
    )

    context = {

        "page_title": "Kesiris",

        "featured_brands": featured_brands,

        "featured_services": featured_services,

        "featured_products": featured_products,

    }

    return render(
        request,
        "core/home.html",
        context
    )