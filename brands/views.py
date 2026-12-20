from django.views.generic import DetailView, ListView

from .models import Brand


class BrandListView(ListView):
    """Catalogue public des marques et activités de l'écosystème Kesiris."""

    model = Brand
    template_name = "brands/brand_list.html"
    context_object_name = "brands"
    paginate_by = 12

    def get_queryset(self):
        return (
            Brand.objects
            .filter(is_active=True)
            .select_related("category")
            .order_by("order", "name")
        )


class BrandDetailView(DetailView):
    """Fiche détaillée d'une marque / activité active de l'écosystème."""

    model = Brand
    template_name = "brands/brand_detail.html"
    context_object_name = "brand"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return (
            Brand.objects
            .filter(is_active=True)
            .select_related("category")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["brand_products"] = (
            self.object.products
            .filter(is_active=True)
            .select_related("category")
            .order_by("order", "name")
        )
        context["brand_services"] = (
            self.object.services
            .filter(is_active=True)
            .select_related("category")
            .order_by("order", "name")
        )
        return context
