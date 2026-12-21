from django.urls import path

from .views import (
    ClienteCreateView,
    ClienteDeleteView,
    ClienteDetailView,
    ClienteListView,
    ClienteUpdateView,
)

app_name = "clientes"

urlpatterns = [
    path("", ClienteListView.as_view(), name="list"),
    path("nuevo/", ClienteCreateView.as_view(), name="create"),
    path("<int:pk>/", ClienteDetailView.as_view(), name="detail"),
    path("<int:pk>/editar/", ClienteUpdateView.as_view(), name="update"),
    path("<int:pk>/eliminar/", ClienteDeleteView.as_view(), name="delete"),
]
