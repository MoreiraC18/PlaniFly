from django import forms

from .models import Reserva


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.Select):
                css_class = "form-select"
            else:
                css_class = "form-control"
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = f"{existing} {css_class}".strip()


class ReservaForm(BootstrapModelForm):
    class Meta:
        model = Reserva
        fields = ["cliente", "paquete", "cantidad_personas", "estado", "observaciones"]
        labels = {
            "cliente": "Cliente",
            "paquete": "Paquete turistico",
            "cantidad_personas": "Cantidad de personas",
            "estado": "Estado",
            "observaciones": "Observaciones",
        }
        widgets = {
            "observaciones": forms.Textarea(attrs={"rows": 3}),
        }
