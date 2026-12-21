from django.contrib import admin

from .models import Reserva


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "paquete", "cantidad_personas", "estado", "total", "fecha_reserva")
    list_filter = ("estado", "paquete")
    search_fields = ("cliente__nombres", "cliente__apellidos", "cliente__cedula", "paquete__nombre")
    readonly_fields = ("total", "fecha_reserva")

# Register your models here.
