from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from accounts.models import Perfil


class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
    
    def clean_email(self):
        email = self.cleaned_data["email"]
        
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Ya existe un usuario con ese email")
        
        return email


class PerfilForm(forms.ModelForm):

    first_name = forms.CharField(
        max_length=150,
        required=False,
        label="Nombre"
    )

    last_name = forms.CharField(
        max_length=150,
        required=False,
        label="Apellido"
    )

    class Meta:
        model = Perfil
        fields = (
            "first_name",
            "last_name",
            "biografia",
            "link_web",
            "nacionalidad",
            "avatar"
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            self.fields["first_name"].initial = self.instance.user.first_name
            self.fields["last_name"].initial = self.instance.user.last_name

    def save(self, commit=True):
        perfil = super().save(commit=commit)

        perfil.user.first_name = self.cleaned_data["first_name"]
        perfil.user.last_name = self.cleaned_data["last_name"]

        if commit:
            perfil.user.save()

        return perfil
