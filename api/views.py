from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ReadOnlyModelViewSet

from clientes.models import Cliente
from paquetes.models import PaqueteTuristico
from reservas.models import Reserva

from .serializers import ClienteSerializer, PaqueteTuristicoSerializer, ReservaSerializer


def serialize_user(user):
    full_name = user.get_full_name().strip() or user.username
    initials = "".join(part[0] for part in full_name.split()[:2]).upper() or "US"

    if user.is_superuser:
        role = "administrador"
    elif user.is_staff:
        role = "personal"
    else:
        role = "usuario"

    return {
        "id": user.pk,
        "username": user.username,
        "full_name": full_name,
        "role": role,
        "avatar": initials,
    }


class LoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        username = str(request.data.get("username", "")).strip()
        password = str(request.data.get("password", ""))
        user = authenticate(request=request, username=username, password=password)

        if user is None or not user.is_active:
            return Response(
                {"detail": "Usuario o contrasena incorrectos."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": serialize_user(user)})


class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({"user": serialize_user(request.user)})


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        request.auth.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ClienteViewSet(ReadOnlyModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class PaqueteTuristicoViewSet(ReadOnlyModelViewSet):
    queryset = PaqueteTuristico.objects.all()
    serializer_class = PaqueteTuristicoSerializer


class ReservaViewSet(ReadOnlyModelViewSet):
    queryset = Reserva.objects.select_related("cliente", "paquete")
    serializer_class = ReservaSerializer
