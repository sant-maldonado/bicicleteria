from django import forms
from .models import Pedido


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['direccion_envio', 'ciudad_envio', 'codigo_postal_envio', 'notas']
        widgets = {
            'direccion_envio': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Dirección de envío'
            }),
            'ciudad_envio': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ciudad'
            }),
            'codigo_postal_envio': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Código postal'
            }),
            'notas': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Notas adicionales (opcional)'
            }),
        }
