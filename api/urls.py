from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ClienteViewSet,
    CurrentUserView,
    LoginView,
    LogoutView,
    PaqueteTuristicoViewSet,
    ReservaViewSet,
)

router = DefaultRouter()
router.register("clientes", ClienteViewSet, basename="cliente")
router.register("paquetes", PaqueteTuristicoViewSet, basename="paquete")
router.register("reservas", ReservaViewSet, basename="reserva")

urlpatterns = [
    path("auth/login/", LoginView.as_view(), name="api-login"),
    path("auth/me/", CurrentUserView.as_view(), name="api-current-user"),
    path("auth/logout/", LogoutView.as_view(), name="api-logout"),
    path("", include(router.urls)),
]
