from django import forms
from .models import Profesor

class ProfesorForm(forms.ModelForm):
    class Meta:
        model = Profesor
        fields = ['nombre_profesor', 'apellido_profesor', 'correo_profesor', 'telefono', 'especialidad']
        widgets = {
            'nombre_profesor': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido_profesor': forms.TextInput(attrs={'class': 'form-control'}),
            'correo_profesor': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'especialidad': forms.TextInput(attrs={'class': 'form-control'}),
        }