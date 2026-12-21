from django.urls import path

from .views import (
    ReservaCreateView,
    ReservaDeleteView,
    ReservaDetailView,
    ReservaListView,
    ReservaUpdateView,
)

app_name = "reservas"

urlpatterns = [
    path("", ReservaListView.as_view(), name="list"),
    path("nueva/", ReservaCreateView.as_view(), name="create"),
    path("<int:pk>/", ReservaDetailView.as_view(), name="detail"),
    path("<int:pk>/editar/", ReservaUpdateView.as_view(), name="update"),
    path("<int:pk>/eliminar/", ReservaDeleteView.as_view(), name="delete"),
]
