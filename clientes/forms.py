from django import forms

from .models import Cliente


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = "form-check-input" if isinstance(field.widget, forms.CheckboxInput) else "form-control"
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = f"{existing} {css_class}".strip()


class ClienteForm(BootstrapModelForm):
    class Meta:
        model = Cliente
        fields = ["cedula", "nombres", "apellidos", "email", "telefono", "ciudad", "activo"]
        labels = {
            "cedula": "Cedula",
            "nombres": "Nombres",
            "apellidos": "Apellidos",
            "email": "Correo",
            "telefono": "Telefono",
            "ciudad": "Ciudad",
            "activo": "Cliente activo",
        }
