from django.db import models

# Create your models here.


class Category(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nom"
    )

    slug = models.SlugField(
        max_length=120,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
        help_text="Classe Bootstrap Icon, exemple : bi bi-cpu"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Active"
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
        verbose_name = "Categorie"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Brand(models.Model):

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
        related_name="brands",
        verbose_name="Categorie"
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

    logo = models.ImageField(
        upload_to="brands/logos/",
        blank=True,
        null=True,
        verbose_name="Logo"
    )

    cover_image = models.ImageField(
        upload_to="brands/covers/",
        blank=True,
        null=True,
        verbose_name="Image de couverture"
    )

    website_url = models.URLField(
        blank=True,
        verbose_name="Site web"
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
        help_text="Exemple : bi bi-building"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Active"
    )

    is_featured = models.BooleanField(
        default=False,
        verbose_name="Afficher sur l'accueil"
    )

    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Ordre d'affichage"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Marque / Activite"
        verbose_name_plural = "Marques / Activites"

    def __str__(self):
        return self.name