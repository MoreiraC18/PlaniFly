from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Sum


class Reserva(models.Model):
    class EstadoReserva(models.TextChoices):
        PENDIENTE = "pendiente", "Pendiente"
        CONFIRMADA = "confirmada", "Confirmada"
        CANCELADA = "cancelada", "Cancelada"

    cliente = models.ForeignKey("clientes.Cliente", on_delete=models.CASCADE, related_name="reservas")
    paquete = models.ForeignKey("paquetes.PaqueteTuristico", on_delete=models.CASCADE, related_name="reservas")
    cantidad_personas = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    estado = models.CharField(max_length=20, choices=EstadoReserva.choices, default=EstadoReserva.PENDIENTE)
    total = models.DecimalField(max_digits=10, decimal_places=2, editable=False, default=0)
    observaciones = models.TextField(blank=True)
    fecha_reserva = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha_reserva"]
        verbose_name = "reserva"
        verbose_name_plural = "reservas"

    def clean(self):
        if not self.paquete_id or not self.cantidad_personas:
            return

        reservas_activas = Reserva.objects.filter(paquete=self.paquete).exclude(estado=self.EstadoReserva.CANCELADA)
        if self.pk:
            reservas_activas = reservas_activas.exclude(pk=self.pk)
        ocupados = reservas_activas.aggregate(total=Sum("cantidad_personas"))["total"] or 0

        if self.estado != self.EstadoReserva.CANCELADA and ocupados + self.cantidad_personas > self.paquete.cupos_totales:
            raise ValidationError(
                {
                    "cantidad_personas": (
                        "No hay cupos suficientes para este paquete. "
                        f"Cupos disponibles: {max(self.paquete.cupos_totales - ocupados, 0)}."
                    )
                }
            )

    def save(self, *args, **kwargs):
        if self.paquete_id and self.cantidad_personas:
            self.total = self.paquete.precio * self.cantidad_personas
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Reserva #{self.pk or 'nueva'} - {self.cliente}"

# Create your models here.
