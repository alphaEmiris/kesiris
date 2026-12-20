from django.views.generic import DetailView, ListView

from .models import Product


class ProductListView(ListView):
    """Catalogue public des produits actifs de l'écosystème Kesiris."""

    model = Product
    template_name = "products/product_list.html"
    context_object_name = "products"
    paginate_by = 12

    def get_queryset(self):
        return (
            Product.objects
            .filter(is_active=True)
            .select_related("category", "brand")
            .order_by("order", "name")
        )


class ProductDetailView(DetailView):
    """Fiche détaillée d'un produit actif."""

    model = Product
    template_name = "products/product_detail.html"
    context_object_name = "product"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return (
            Product.objects
            .filter(is_active=True)
            .select_related("category", "brand")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["related_products"] = (
            Product.objects
            .filter(is_active=True)
            .exclude(pk=self.object.pk)
            .select_related("category", "brand")
            .order_by("order", "name")[:4]
        )
        return context
