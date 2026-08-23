from django.contrib import admin

# Register your models here.
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "product_type",
        "brand",
        "category",
        "is_active",
        "is_featured",
        "order",
    )

    list_filter = (
        "product_type",
        "is_active",
        "is_featured",
        "category",
        "brand",
    )

    search_fields = (
        "name",
        "tagline",
        "short_description",
        "description",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    ordering = (
        "order",
        "name",
    )

    fieldsets = (

        (
            "Informations generales",
            {
                "fields": (
                    "name",
                    "slug",
                    "product_type",
                    "brand",
                    "category",
                    "tagline",
                )
            }
        ),

        (
            "Contenu",
            {
                "fields": (
                    "short_description",
                    "description",
                )
            }
        ),

        (
            "Medias",
            {
                "fields": (
                    "logo",
                    "image",
                )
            }
        ),

        (
            "Prix",
            {
                "fields": (
                    "price",
                    "currency",
                )
            }
        ),

        (
            "Liens",
            {
                "fields": (
                    "website_url",
                    "cta_text",
                    "cta_url",
                )
            }
        ),

        (
            "Publication",
            {
                "fields": (
                    "is_active",
                    "is_featured",
                    "order",
                )
            }
        ),

        (
            "Dates",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            }
        ),
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )