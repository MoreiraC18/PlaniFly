from rest_framework import serializers

from clientes.models import Cliente
from paquetes.models import PaqueteTuristico
from reservas.models import Reserva


class ClienteSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.ReadOnlyField()

    class Meta:
        model = Cliente
        fields = "__all__"


class PaqueteTuristicoSerializer(serializers.ModelSerializer):
    duracion_dias = serializers.ReadOnlyField()
    cupos_reservados = serializers.ReadOnlyField()
    cupos_disponibles = serializers.ReadOnlyField()

    class Meta:
        model = PaqueteTuristico
        fields = "__all__"


class ReservaSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source="cliente.nombre_completo", read_only=True)
    paquete_nombre = serializers.CharField(source="paquete.nombre", read_only=True)

    class Meta:
        model = Reserva
        fields = "__all__"
