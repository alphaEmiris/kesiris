from django.db import models

# Create your models here.

class CustomPage(models.Model):

    title = models.CharField(
        max_length=200,
        verbose_name="Titre"
    )

    slug = models.SlugField(
        max_length=220,
        unique=True
    )

    meta_title = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Meta title"
    )

    meta_description = models.TextField(
        blank=True,
        verbose_name="Meta description"
    )

    html_content = models.TextField(
        blank=True,
        verbose_name="HTML personnalise"
    )

    css_content = models.TextField(
        blank=True,
        verbose_name="CSS personnalise"
    )

    js_content = models.TextField(
        blank=True,
        verbose_name="JavaScript personnalise"
    )

    is_published = models.BooleanField(
        default=False,
        verbose_name="Publiee"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["title"]
        verbose_name = "Page personnalisee"
        verbose_name_plural = "Pages personnalisees"

    def __str__(self):
        return self.title