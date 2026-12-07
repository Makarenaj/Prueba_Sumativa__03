import re
from django import forms
from django.core.exceptions import ValidationError
from .models import Reserva
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

def validar_rut(valor):
    rut = valor.replace('.', '').replace('-', '').upper().strip()
    if not re.fullmatch(r'\d{7,8}[0-9K]', rut):
        raise ValidationError('Formato de RUT inválido. Ejemplo: 12.345.678-5')
    cuerpo, dv = rut[:-1], rut[-1]
    suma, mult = 0, 2
    for digito in reversed(cuerpo):
        suma += int(digito) * mult
        mult = 2 if mult == 7 else mult + 1
    resto = 11 - (suma % 11)
    esperado = '0' if resto == 11 else 'K' if resto == 10 else str(resto)
    if dv != esperado:
        raise ValidationError('El dígito verificador del RUT es incorrecto.')
    return f"{int(cuerpo):,}".replace(",", ".") + "-" + dv


fields = ['rut', 'cantidad']

def __init__(self, *args, comic=None, usuario=None, **kwargs):
    super().__init__(*args, **kwargs)
    self.instance.comic = comic
    self.instance.usuario = usuario

    def __init__(self, *args, comic=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.instance.comic = comic  # el modelo usa el cómic para validar stock

    def clean_rut(self):
        return validar_rut(self.cleaned_data['rut'])


class RegistroForm(UserCreationForm):
    first_name = forms.CharField(label='Nombre', max_length=150)
    email = forms.EmailField(label='Correo')

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'first_name', 'email']

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError('Ya existe una cuenta con este correo.')
        return email