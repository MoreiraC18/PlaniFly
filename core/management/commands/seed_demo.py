from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from clientes.models import Cliente
from paquetes.models import PaqueteTuristico
from reservas.models import Reserva


class Command(BaseCommand):
    help = "Carga un conjunto amplio de datos de prueba para PlaniFly."

    def handle(self, *args, **options):
        user_model = get_user_model()
        if not user_model.objects.filter(username="admin").exists():
            user_model.objects.create_superuser("admin", "admin@planifly.local", "admin123")

        clientes = [
            ("0912345678", "Camila", "Mendoza", "camila.mendoza@example.com", "0991112222", "Guayaquil", True),
            ("0923456789", "Daniel", "Torres", "daniel.torres@example.com", "0983334444", "Quito", True),
            ("0934567890", "Valeria", "Rojas", "valeria.rojas@example.com", "0975556666", "Cuenca", True),
            ("0945678901", "Mateo", "Cedeño", "mateo.cedeno@example.com", "0967778888", "Manta", True),
            ("0956789012", "Sofia", "Villacis", "sofia.villacis@example.com", "0952223344", "Ambato", True),
            ("0967890123", "Andres", "Zambrano", "andres.zambrano@example.com", "0945556677", "Portoviejo", False),
            ("0978901234", "Lucia", "Paredes", "lucia.paredes@example.com", "0938889900", "Loja", True),
            ("0989012345", "Nicolas", "Salazar", "nicolas.salazar@example.com", "0921234567", "Riobamba", True),
            ("0990123456", "Elena", "Mora", "elena.mora@example.com", "0917654321", "Machala", False),
            ("0901234567", "Javier", "Ortega", "javier.ortega@example.com", "0992468135", "Ibarra", True),
        ]
        for cedula, nombres, apellidos, email, telefono, ciudad, activo in clientes:
            Cliente.objects.update_or_create(cedula=cedula, defaults={"nombres": nombres, "apellidos": apellidos, "email": email, "telefono": telefono, "ciudad": ciudad, "activo": activo})

        paquetes = [
            ("Escapada Galapagos", "Isla Santa Cruz", "Ecuador", "ecoturismo", "Playas, senderos naturales y zonas de observacion.", date(2026, 9, 12), date(2026, 9, 16), "620.00", 18, True, "https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=900&q=80"),
            ("Ruta Andina Cultural", "Quito y Otavalo", "Ecuador", "cultural", "Centros patrimoniales, mercados y miradores andinos.", date(2026, 10, 4), date(2026, 10, 7), "280.00", 24, True, "https://images.unsplash.com/photo-1587376459653-6671c1dd634a?auto=format&fit=crop&w=900&q=80"),
            ("Aventura Banos", "Banos de Agua Santa", "Ecuador", "aventura", "Canopy, cascadas, bicicleta y actividades al aire libre.", date(2026, 11, 15), date(2026, 11, 18), "340.00", 20, True, "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=900&q=80"),
            ("Sol y Surf Montanita", "Montanita", "Ecuador", "playa", "Clases de surf, playa y recorrido por la Ruta del Spondylus.", date(2026, 12, 5), date(2026, 12, 8), "245.00", 22, True, "https://images.unsplash.com/photo-1502680390469-be75c86b636f?auto=format&fit=crop&w=900&q=80"),
            ("Amazonia Viva", "Tena", "Ecuador", "ecoturismo", "Navegacion, caminatas y convivencia con comunidades amazonicas.", date(2027, 1, 18), date(2027, 1, 22), "410.00", 16, True, "https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?auto=format&fit=crop&w=900&q=80"),
            ("Cuenca Patrimonial", "Cuenca", "Ecuador", "cultural", "Arquitectura, museos, gastronomia y artesanias locales.", date(2027, 2, 6), date(2027, 2, 9), "260.00", 25, True, "https://images.unsplash.com/photo-1526392060635-9d6019884377?auto=format&fit=crop&w=900&q=80"),
            ("Cotopaxi en Familia", "Parque Nacional Cotopaxi", "Ecuador", "familiar", "Naturaleza, senderos sencillos y actividades para toda la familia.", date(2027, 3, 12), date(2027, 3, 14), "195.00", 30, True, "https://images.unsplash.com/photo-1464278533981-50106e6176b1?auto=format&fit=crop&w=900&q=80"),
            ("Mindo Aventura", "Mindo", "Ecuador", "aventura", "Bosque nublado, tarabita, tubing y observacion de aves.", date(2027, 4, 9), date(2027, 4, 11), "225.00", 18, False, "https://images.unsplash.com/photo-1448375240586-882707db888b?auto=format&fit=crop&w=900&q=80"),
        ]
        for nombre, destino, pais, tipo, descripcion, salida, retorno, precio, cupos, activo, imagen in paquetes:
            PaqueteTuristico.objects.update_or_create(nombre=nombre, defaults={"destino": destino, "pais": pais, "tipo": tipo, "descripcion": descripcion, "fecha_salida": salida, "fecha_retorno": retorno, "precio": Decimal(precio), "cupos_totales": cupos, "activo": activo, "imagen_url": imagen})

        reservas = [
            ("0912345678", "Escapada Galapagos", 2, "confirmada", "Habitacion doble."),
            ("0923456789", "Ruta Andina Cultural", 3, "pendiente", "Pendiente confirmacion de pago."),
            ("0934567890", "Aventura Banos", 2, "confirmada", "Incluye actividad de canopy."),
            ("0945678901", "Sol y Surf Montanita", 1, "pendiente", "Solicita clase de surf para principiante."),
            ("0956789012", "Amazonia Viva", 2, "confirmada", "Preferencia de alimentacion vegetariana."),
            ("0967890123", "Cuenca Patrimonial", 1, "cancelada", "Cancelada por cambio de fecha."),
            ("0978901234", "Cotopaxi en Familia", 4, "confirmada", "Viajan dos adultos y dos menores."),
            ("0989012345", "Escapada Galapagos", 1, "pendiente", "Solicita informacion de vuelos."),
            ("0990123456", "Ruta Andina Cultural", 2, "cancelada", "Cliente no completo el pago."),
            ("0901234567", "Aventura Banos", 3, "confirmada", "Grupo de tres amigos."),
            ("0912345678", "Sol y Surf Montanita", 2, "pendiente", "Requiere transporte desde Guayaquil."),
            ("0923456789", "Amazonia Viva", 2, "confirmada", "Solicita guia bilingue."),
            ("0934567890", "Cuenca Patrimonial", 1, "pendiente", "Interes en recorrido gastronomico."),
            ("0945678901", "Cotopaxi en Familia", 3, "confirmada", "Solicita equipo para clima frio."),
            ("0956789012", "Mindo Aventura", 2, "cancelada", "Paquete temporalmente inactivo."),
        ]
        Reserva.objects.filter(observaciones__startswith="[DEMO AMPLIADO]").delete()
        for cedula, paquete_nombre, personas, estado, observacion in reservas:
            Reserva.objects.create(cliente=Cliente.objects.get(cedula=cedula), paquete=PaqueteTuristico.objects.get(nombre=paquete_nombre), cantidad_personas=personas, estado=estado, observaciones=f"[DEMO AMPLIADO] {observacion}")

        self.stdout.write(self.style.SUCCESS(f"Datos listos: {Cliente.objects.count()} clientes, {PaqueteTuristico.objects.count()} paquetes y {Reserva.objects.count()} reservas."))
