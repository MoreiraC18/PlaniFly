from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Sum


class PaqueteTuristico(models.Model):
    class TipoViaje(models.TextChoices):
        PLAYA = "playa", "Playa"
        CULTURAL = "cultural", "Cultural"
        AVENTURA = "aventura", "Aventura"
        ECOTURISMO = "ecoturismo", "Ecoturismo"
        FAMILIAR = "familiar", "Familiar"

    nombre = models.CharField(max_length=120)
    destino = models.CharField(max_length=100)
    pais = models.CharField(max_length=80)
    tipo = models.CharField(max_length=20, choices=TipoViaje.choices, default=TipoViaje.CULTURAL)
    descripcion = models.TextField()
    fecha_salida = models.DateField()
    fecha_retorno = models.DateField()
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(1)])
    cupos_totales = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    activo = models.BooleanField(default=True)
    imagen_url = models.URLField(blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["fecha_salida", "destino"]
        verbose_name = "paquete turistico"
        verbose_name_plural = "paquetes turisticos"

    def clean(self):
        if self.fecha_salida and self.fecha_retorno and self.fecha_retorno < self.fecha_salida:
            raise ValidationError({"fecha_retorno": "La fecha de retorno no puede ser anterior a la salida."})

    @property
    def duracion_dias(self):
        return (self.fecha_retorno - self.fecha_salida).days + 1

    @property
    def cupos_reservados(self):
        total = self.reservas.exclude(estado="cancelada").aggregate(total=Sum("cantidad_personas"))["total"]
        return total or 0

    @property
    def cupos_disponibles(self):
        return max(self.cupos_totales - self.cupos_reservados, 0)

    def __str__(self):
        return f"{self.nombre} - {self.destino}"

# Create your models here.
