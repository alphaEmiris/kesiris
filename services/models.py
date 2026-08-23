from django.db import models

# Create your models here.
from brands.models import Category, Brand


class Service(models.Model):

    name = models.CharField(
        max_length=150,
        unique=True,
        verbose_name="Nom"
    )

    slug = models.SlugField(
        max_length=180,
        unique=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="services",
        verbose_name="Categorie"
    )

    brand = models.ForeignKey(
        Brand,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="services",
        verbose_name="Marque"
    )

    tagline = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Slogan"
    )

    short_description = models.TextField(
        blank=True,
        verbose_name="Description courte"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description complete"
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
        help_text="Exemple : bi bi-code-slash"
    )

    image = models.ImageField(
        upload_to="services/",
        blank=True,
        null=True
    )

    price_text = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Prix affiche"
    )

    cta_text = models.CharField(
        max_length=100,
        default="En savoir plus",
        verbose_name="Texte du bouton"
    )

    cta_url = models.URLField(
        blank=True,
        verbose_name="URL du bouton"
    )

    is_active = models.BooleanField(
        default=True
    )

    is_featured = models.BooleanField(
        default=False,
        verbose_name="Afficher sur l'accueil"
    )

    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Ordre"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Service"
        verbose_name_plural = "Services"

    def __str__(self):
        return self.name