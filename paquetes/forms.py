from django import forms

from .models import PaqueteTuristico


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                css_class = "form-check-input"
            elif isinstance(field.widget, forms.Select):
                css_class = "form-select"
            else:
                css_class = "form-control"
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = f"{existing} {css_class}".strip()


class PaqueteTuristicoForm(BootstrapModelForm):
    class Meta:
        model = PaqueteTuristico
        fields = [
            "nombre",
            "destino",
            "pais",
            "tipo",
            "descripcion",
            "fecha_salida",
            "fecha_retorno",
            "precio",
            "cupos_totales",
            "activo",
            "imagen_url",
        ]
        labels = {
            "nombre": "Nombre del paquete",
            "destino": "Destino",
            "pais": "Pais",
            "tipo": "Tipo de viaje",
            "descripcion": "Descripcion",
            "fecha_salida": "Fecha de salida",
            "fecha_retorno": "Fecha de retorno",
            "precio": "Precio por persona",
            "cupos_totales": "Cupos totales",
            "activo": "Paquete activo",
            "imagen_url": "URL de imagen",
        }
        widgets = {
            "fecha_salida": forms.DateInput(attrs={"type": "date"}),
            "fecha_retorno": forms.DateInput(attrs={"type": "date"}),
            "descripcion": forms.Textarea(attrs={"rows": 4}),
        }
