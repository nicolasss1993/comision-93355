from django.db import models
from django.contrib.auth.models import User


class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="perfil")
    avatar = models.ImageField(
        upload_to="avatars/",
        null=True,
        blank=True,
        default="default/default-avatar.png"
    )
    nacionalidad = models.CharField(max_length=50, blank=True)
    biografia = models.TextField(max_length=700, blank=True)
    link_web = models.URLField(max_length=300, blank=True)

    def __str__(self):
        return f"Nombre: {self.user.first_name} Apellido: {self.user.last_name}"
