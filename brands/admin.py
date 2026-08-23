from django.contrib import admin

# Register your models here.
from .models import Category, Brand


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "is_active",
        "order",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "description",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    ordering = (
        "order",
        "name",
    )


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "category",
        "is_active",
        "is_featured",
        "order",
    )

    list_filter = (
        "is_active",
        "is_featured",
        "category",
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
                    "cover_image",
                    "icon",
                )
            }
        ),

        (
            "Liens",
            {
                "fields": (
                    "website_url",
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