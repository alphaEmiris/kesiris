from django.contrib import admin

# Register your models here.
from .models import CustomPage


@admin.register(CustomPage)
class CustomPageAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "slug",
        "is_published",
        "updated_at",
    )

    list_filter = (
        "is_published",
    )

    search_fields = (
        "title",
        "meta_title",
        "meta_description",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    fieldsets = (

        (
            "Informations",
            {
                "fields": (
                    "title",
                    "slug",
                )
            }
        ),

        (
            "SEO",
            {
                "fields": (
                    "meta_title",
                    "meta_description",
                )
            }
        ),

        (
            "HTML",
            {
                "fields": (
                    "html_content",
                )
            }
        ),

        (
            "CSS",
            {
                "fields": (
                    "css_content",
                )
            }
        ),

        (
            "JavaScript",
            {
                "fields": (
                    "js_content",
                )
            }
        ),

        (
            "Publication",
            {
                "fields": (
                    "is_published",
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