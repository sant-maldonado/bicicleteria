from django import forms
from .models import Bicicleta, Categoria, Marca


class FiltroBicicletaForm(forms.Form):
    TIPO_CHOICES = [('', 'Todos los tipos')] + Bicicleta.TIPO_CHOICES

    tipo = forms.ChoiceField(
        choices=TIPO_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.all(),
        required=False,
        empty_label='Todas las categorías',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    marca = forms.ModelChoiceField(
        queryset=Marca.objects.all(),
        required=False,
        empty_label='Todas las marcas',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    precio_min = forms.DecimalField(
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Precio mín.'
        })
    )
    precio_max = forms.DecimalField(
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Precio máx.'
        })
    )
    busqueda = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar bicicletas...'
        })
    )
