from django.urls import path

from .views import (
    PaqueteCreateView,
    PaqueteDeleteView,
    PaqueteDetailView,
    PaqueteListView,
    PaqueteUpdateView,
)

app_name = "paquetes"

urlpatterns = [
    path("", PaqueteListView.as_view(), name="list"),
    path("nuevo/", PaqueteCreateView.as_view(), name="create"),
    path("<int:pk>/", PaqueteDetailView.as_view(), name="detail"),
    path("<int:pk>/editar/", PaqueteUpdateView.as_view(), name="update"),
    path("<int:pk>/eliminar/", PaqueteDeleteView.as_view(), name="delete"),
]
