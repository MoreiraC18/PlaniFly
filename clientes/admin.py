from django.contrib import admin

from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("cedula", "nombres", "apellidos", "email", "telefono", "ciudad", "activo")
    list_filter = ("activo", "ciudad")
    search_fields = ("cedula", "nombres", "apellidos", "email")

# Register your models here.
