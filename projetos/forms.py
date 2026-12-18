from django import forms
from django.core.exceptions import ValidationError

from .models import Integrante, Projeto
from django.forms import inlineformset_factory

class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ['titulo', 'resumo', 'area', 'orientador', 'coorientador', 'banner']

        widgets = {
            'banner': forms.FileInput()
        }

        def clean_titulo(self):
            titulo = self.clean_data.get('titulo')
            if titulo == titulo.upper():
                raise ValidationError("O título não pode ser escrito todo em letras maiúsculas.")
            return titulo

IntegranteFormSet = inlineformset_factory(
    Projeto,
    Integrante,
    fields=['nome', 'matricula'],
    min_num=1,
    extra=2,
    validate_min=True,
)