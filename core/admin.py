from django.contrib import admin

# Register your models here.
from .models import SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):

    list_display = (
        "company_name",
        "email",
        "phone",
        "updated_at",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )