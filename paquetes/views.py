from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import PaqueteTuristicoForm
from .models import PaqueteTuristico


class PaqueteListView(LoginRequiredMixin, ListView):
    model = PaqueteTuristico
    template_name = "paquetes/paquete_list.html"
    context_object_name = "paquetes"
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get("q", "").strip()
        tipo = self.request.GET.get("tipo", "").strip()
        if q:
            queryset = queryset.filter(
                Q(nombre__icontains=q)
                | Q(destino__icontains=q)
                | Q(pais__icontains=q)
                | Q(descripcion__icontains=q)
            )
        if tipo:
            queryset = queryset.filter(tipo=tipo)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["q"] = self.request.GET.get("q", "")
        context["tipo"] = self.request.GET.get("tipo", "")
        context["tipos"] = PaqueteTuristico.TipoViaje.choices
        context["total_paquetes"] = PaqueteTuristico.objects.count()
        context["paquetes_activos"] = PaqueteTuristico.objects.filter(activo=True).count()
        context["paquetes_inactivos"] = PaqueteTuristico.objects.filter(activo=False).count()
        context["resultados"] = self.get_queryset().count()
        return context


class PaqueteDetailView(LoginRequiredMixin, DetailView):
    model = PaqueteTuristico
    template_name = "paquetes/paquete_detail.html"


class PaqueteCreateView(LoginRequiredMixin, CreateView):
    model = PaqueteTuristico
    form_class = PaqueteTuristicoForm
    template_name = "paquetes/paquete_form.html"
    success_url = reverse_lazy("paquetes:list")

    def form_valid(self, form):
        messages.success(self.request, "Paquete turistico creado correctamente.")
        return super().form_valid(form)


class PaqueteUpdateView(LoginRequiredMixin, UpdateView):
    model = PaqueteTuristico
    form_class = PaqueteTuristicoForm
    template_name = "paquetes/paquete_form.html"
    success_url = reverse_lazy("paquetes:list")

    def form_valid(self, form):
        messages.success(self.request, "Paquete turistico actualizado correctamente.")
        return super().form_valid(form)


class PaqueteDeleteView(LoginRequiredMixin, DeleteView):
    model = PaqueteTuristico
    template_name = "paquetes/paquete_confirm_delete.html"
    success_url = reverse_lazy("paquetes:list")

    def form_valid(self, form):
        messages.success(self.request, "Paquete turistico eliminado correctamente.")
        return super().form_valid(form)

# Create your views here.
