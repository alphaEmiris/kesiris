from django.contrib import admin

# Register your models here.
from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "category",
        "brand",
        "is_active",
        "is_featured",
        "order",
    )

    list_filter = (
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
                    "category",
                    "brand",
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
            "Presentation",
            {
                "fields": (
                    "icon",
                    "image",
                    "price_text",
                )
            }
        ),

        (
            "Bouton d'action",
            {
                "fields": (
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