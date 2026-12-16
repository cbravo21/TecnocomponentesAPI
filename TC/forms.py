from django.contrib.auth.models import User
from django import forms
from datetime import date
from .models import Componente


class ComponenteForm(forms.ModelForm):

    categoria = forms.ChoiceField(
        label='Categoría',
        choices=[('', '- Seleccione una categoría -')] + Componente.CATEGORIAS,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    class Meta:
        model = Componente
        fields = '__all__'

        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Ryzen 5 5600X'}),
            'detalle': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Procesador 6 núcleos'}),
            'marca': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: AMD'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 149990'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 12'}),
            'fecha_ingreso': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}, format='%Y-%m-%d'),
            'imagen': forms.FileInput(attrs={'class': 'form-control'}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre']
        if len(nombre.strip()) < 3:
            raise forms.ValidationError('El nombre debe tener al menos 3 caracteres.')
        return nombre

    def clean_marca(self):
        marca = self.cleaned_data['marca']
        if len(marca.strip()) < 2:
            raise forms.ValidationError('La marca debe tener al menos 2 caracteres.')
        if marca.isdigit():
            raise forms.ValidationError('La marca no puede ser solo números.')
        return marca

    def clean_precio(self):
        precio = self.cleaned_data['precio']
        if precio <= 0:
            raise forms.ValidationError('El precio debe ser mayor a 0.')
        if precio > 5000000:
            raise forms.ValidationError('El precio no puede superar los $5.000.000.')
        return precio

    def clean_stock(self):
        stock = self.cleaned_data['stock']
        if stock < 0:
            raise forms.ValidationError('El stock no puede ser negativo.')
        if stock > 500:
            raise forms.ValidationError('El stock máximo permitido es 500 unidades.')
        return stock

    def clean_fecha_ingreso(self):
        fecha = self.cleaned_data['fecha_ingreso']
        if fecha > date.today():
            raise forms.ValidationError('La fecha de ingreso no puede ser futura.')
        return fecha

    def clean_imagen(self):
        imagen = self.cleaned_data['imagen']
        if imagen and imagen.size > 2 * 1024 * 1024:
            raise forms.ValidationError('La imagen no puede pesar más de 2 MB.')
        return imagen



class RegistroForm(forms.Form):
    username = forms.CharField(label='Nombre de usuario', max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control'}))
    first_name = forms.CharField(label='Nombre', max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(label='Apellido', max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label='Correo',
        widget=forms.EmailInput(attrs={'class': 'form-control'}))
    rut = forms.CharField(label='RUT', max_length=12,
        widget=forms.TextInput(attrs={'class': 'form-control'}))
    telefono = forms.CharField(label='Teléfono', max_length=15,
        widget=forms.TextInput(attrs={'class': 'form-control'}))
    direccion = forms.CharField(label='Dirección', max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Contraseña',
        widget=forms.PasswordInput(attrs={'class': 'form-control'}))



    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Ese nombre de usuario ya está ocupado.')
        return username

    def clean_rut(self):
        rut = self.cleaned_data['rut']
        if len(rut) < 9:
            raise forms.ValidationError('El RUT debe tener al menos 9 caracteres (con guion).')
        if '-' not in rut:
            raise forms.ValidationError('El RUT debe llevar guion. Ej: 12345678-9')
        return rut

    def clean_telefono(self):
        telefono = self.cleaned_data['telefono']
        if not telefono.isdigit():
            raise forms.ValidationError('El teléfono solo puede tener números.')
        if len(telefono) != 9:
            raise forms.ValidationError('El teléfono debe tener 9 dígitos.')
        return telefono

    def clean_password(self):
        password = self.cleaned_data['password']
        if len(password) < 6:
            raise forms.ValidationError('La contraseña debe tener al menos 6 caracteres.')
        return password




