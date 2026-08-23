from django.db import models

# Create your models here.


class SiteSettings(models.Model):
    """
    Configuration generale du site Kesiris.

    L'objectif est d'avoir une seule configuration
    globale du site.
    """

    company_name = models.CharField(
        max_length=150,
        default="Kesiris",
        verbose_name="Nom de l'entreprise"
    )

    tagline = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Slogan"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description"
    )

    logo = models.ImageField(
        upload_to="site/",
        blank=True,
        null=True,
        verbose_name="Logo"
    )

    favicon = models.ImageField(
        upload_to="site/",
        blank=True,
        null=True,
        verbose_name="Favicon"
    )

    email = models.EmailField(
        blank=True,
        verbose_name="Email"
    )

    phone = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="Telephone"
    )

    address = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Adresse"
    )

    facebook = models.URLField(
        blank=True
    )

    instagram = models.URLField(
        blank=True
    )

    youtube = models.URLField(
        blank=True
    )

    linkedin = models.URLField(
        blank=True
    )

    twitter = models.URLField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        verbose_name = "Configuration du site"
        verbose_name_plural = "Configuration du site"

    def __str__(self):
        return self.company_name