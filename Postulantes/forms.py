from django import forms
from Postulantes.models import Postulante, Entrevista


class PostulanteForm(forms.ModelForm):

    class Meta:
        model = Postulante
        fields = [
            "apellidoynombre",
            "dni",
            "domicilio",
            "telefono",
            "opinion",
            "cv",
        ]

    def __init__(self, *args, **kwargs):
        super(PostulanteForm, self).__init__(*args, **kwargs)
        self.fields["apellidoynombre"].widget.attrs.update({"class": "form-control"})
        self.fields["dni"].widget.attrs.update({"class": "form-control"})
        self.fields["domicilio"].widget.attrs.update({"class": "form-control"})
        self.fields["telefono"].widget.attrs.update({"class": "form-control"})
        self.fields["opinion"].widget.attrs.update({"class": "form-control"})
        self.fields["cv"].widget.attrs.update({"class": "form-control"})


class EntrevistaForm(forms.ModelForm):

    class Meta:
        model = Entrevista
        fields = [
            "fecha",
            "notas",
        ]

    def __init__(self, *args, **kwargs):
        super(EntrevistaForm, self).__init__(*args, **kwargs)
        self.fields['fecha'].widget = forms.DateInput(
            format='%Y-%m-%d',
            attrs={'type': 'date', 'class': 'form-control', }
        )
        self.fields['notas'].widget.attrs.update({
            'class': 'form-control',
            'rows': 5,
            'style': 'reasize: none;',
        })
