from django.views.generic import DetailView, ListView

from .models import Service


class ServiceListView(ListView):
    """Catalogue public des services actifs proposés par Kesiris."""

    model = Service
    template_name = "services/service_list.html"
    context_object_name = "services"
    paginate_by = 12

    def get_queryset(self):
        return (
            Service.objects
            .filter(is_active=True)
            .select_related("category", "brand")
            .order_by("order", "name")
        )


class ServiceDetailView(DetailView):
    """Fiche détaillée d'un service actif."""

    model = Service
    template_name = "services/service_detail.html"
    context_object_name = "service"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return (
            Service.objects
            .filter(is_active=True)
            .select_related("category", "brand")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["related_services"] = (
            Service.objects
            .filter(is_active=True)
            .exclude(pk=self.object.pk)
            .select_related("category", "brand")
            .order_by("order", "name")[:4]
        )
        return context
