from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render

from clientes.models import Cliente
from paquetes.models import PaqueteTuristico
from reservas.models import Reserva


@login_required
def home(request):
    reservas_confirmadas = Reserva.objects.filter(estado=Reserva.EstadoReserva.CONFIRMADA)
    context = {
        "total_clientes": Cliente.objects.count(),
        "total_paquetes": PaqueteTuristico.objects.count(),
        "total_reservas": Reserva.objects.count(),
        "reservas_pendientes": Reserva.objects.filter(estado=Reserva.EstadoReserva.PENDIENTE).count(),
        "ingresos_confirmados": reservas_confirmadas.aggregate(total=Sum("total"))["total"] or 0,
        "paquetes_recientes": PaqueteTuristico.objects.filter(activo=True)[:4],
        "reservas_recientes": Reserva.objects.select_related("cliente", "paquete")[:6],
    }
    return render(request, "core/home.html", context)

# Create your views here.
