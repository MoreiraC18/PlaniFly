from django.contrib import admin

from .models import PaqueteTuristico


@admin.register(PaqueteTuristico)
class PaqueteTuristicoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "destino", "pais", "tipo", "fecha_salida", "precio", "cupos_totales", "activo")
    list_filter = ("activo", "tipo", "pais")
    search_fields = ("nombre", "destino", "pais")

# Register your models here.
