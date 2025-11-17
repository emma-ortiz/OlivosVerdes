from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import PerfilCliente

# Usamos UserCreationForm para manejar la seguridad de las contraseñas
class RegistroClienteForm(UserCreationForm):
    # Campo extra del modelo User (aunque en el HTML lo usamos como campo de texto)
    email = forms.EmailField(required=True, label='Correo Electrónico')
    first_name = forms.CharField(required=True, label='Nombre Completo')
    
    # Campo extra de tu modelo PerfilCliente
    direccion_entrega = forms.CharField(max_length=255, required=True, label='Dirección de Entrega')

    class Meta:
        # Base: el formulario hereda los campos username, password, password2 de UserCreationForm
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'first_name')
        
    def save(self, commit=True):
        # 1. Guarda el usuario base (username, password, first_name)
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"] # Asignamos el email
        user.first_name = self.cleaned_data["first_name"] # Asignamos el nombre
        
        # Opcional: Usar el correo como username para el login
        user.username = self.cleaned_data["email"] 

        if commit:
            user.save()
            
            # 2. Crea el objeto PerfilCliente asociado
            perfil = PerfilCliente.objects.create(
                usuario=user,
                direccion_entrega=self.cleaned_data["direccion_entrega"]
            )
            perfil.save()
            
        return user