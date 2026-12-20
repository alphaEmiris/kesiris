from django.db import models

from brands.models import Brand, Category


class Product(models.Model):

    class ProductType(models.TextChoices):
        SAAS = "saas", "SaaS"
        DIGITAL = "digital", "Produit numerique"
        PHYSICAL = "physical", "Produit physique"
        TRAINING = "training", "Formation"
        OTHER = "other", "Autre"

    class ProductStatus(models.TextChoices):
        AVAILABLE = "available", "Disponible"
        BETA = "beta", "Bêta"
        COMING_SOON = "coming_soon", "Bientôt"

    name = models.CharField(
        max_length=150,
        unique=True,
        verbose_name="Nom",
    )

    slug = models.SlugField(
        max_length=180,
        unique=True,
    )

    product_type = models.CharField(
        max_length=30,
        choices=ProductType.choices,
        default=ProductType.SAAS,
        verbose_name="Type",
    )

    status = models.CharField(
        max_length=20,
        choices=ProductStatus.choices,
        default=ProductStatus.AVAILABLE,
        verbose_name="Statut",
    )

    brand = models.ForeignKey(
        Brand,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
        verbose_name="Marque",
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
        verbose_name="Categorie",
    )

    tagline = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Slogan",
    )

    short_description = models.TextField(
        blank=True,
    )

    description = models.TextField(
        blank=True,
    )

    logo = models.ImageField(
        upload_to="products/logos/",
        blank=True,
        null=True,
    )

    image = models.ImageField(
        upload_to="products/images/",
        blank=True,
        null=True,
    )

    website_url = models.URLField(
        blank=True,
        verbose_name="URL du produit",
    )

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
    )

    currency = models.CharField(
        max_length=10,
        default="XAF",
    )

    cta_text = models.CharField(
        max_length=100,
        default="Decouvrir",
    )

    cta_url = models.URLField(
        blank=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    is_featured = models.BooleanField(
        default=False,
        verbose_name="Afficher sur l'accueil",
    )

    order = models.PositiveIntegerField(
        default=0,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Produit"
        verbose_name_plural = "Produits"

    def __str__(self):
        return self.name
