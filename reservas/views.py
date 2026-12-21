from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import ReservaForm
from .models import Reserva


class ReservaListView(LoginRequiredMixin, ListView):
    model = Reserva
    template_name = "reservas/reserva_list.html"
    context_object_name = "reservas"
    paginate_by = 8

    def get_queryset(self):
        queryset = super().get_queryset().select_related("cliente", "paquete")
        q = self.request.GET.get("q", "").strip()
        estado = self.request.GET.get("estado", "").strip()
        if q:
            queryset = queryset.filter(
                Q(cliente__nombres__icontains=q)
                | Q(cliente__apellidos__icontains=q)
                | Q(cliente__cedula__icontains=q)
                | Q(paquete__nombre__icontains=q)
                | Q(paquete__destino__icontains=q)
            )
        if estado:
            queryset = queryset.filter(estado=estado)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["q"] = self.request.GET.get("q", "")
        context["estado"] = self.request.GET.get("estado", "")
        context["estados"] = Reserva.EstadoReserva.choices
        context["total_reservas"] = Reserva.objects.count()
        context["reservas_pendientes"] = Reserva.objects.filter(estado=Reserva.EstadoReserva.PENDIENTE).count()
        context["reservas_confirmadas"] = Reserva.objects.filter(estado=Reserva.EstadoReserva.CONFIRMADA).count()
        context["resultados"] = self.get_queryset().count()
        return context


class ReservaDetailView(LoginRequiredMixin, DetailView):
    model = Reserva
    template_name = "reservas/reserva_detail.html"


class ReservaCreateView(LoginRequiredMixin, CreateView):
    model = Reserva
    form_class = ReservaForm
    template_name = "reservas/reserva_form.html"
    success_url = reverse_lazy("reservas:list")

    def form_valid(self, form):
        messages.success(self.request, "Reserva registrada correctamente.")
        return super().form_valid(form)


class ReservaUpdateView(LoginRequiredMixin, UpdateView):
    model = Reserva
    form_class = ReservaForm
    template_name = "reservas/reserva_form.html"
    success_url = reverse_lazy("reservas:list")

    def form_valid(self, form):
        messages.success(self.request, "Reserva actualizada correctamente.")
        return super().form_valid(form)


class ReservaDeleteView(LoginRequiredMixin, DeleteView):
    model = Reserva
    template_name = "reservas/reserva_confirm_delete.html"
    success_url = reverse_lazy("reservas:list")

    def form_valid(self, form):
        messages.success(self.request, "Reserva eliminada correctamente.")
        return super().form_valid(form)

# Create your views here.
