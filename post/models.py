import uuid
from django.db import models


def generar_codigo():
    return uuid.uuid4().hex  # uglhauhfd-lajshdla-lajhfjkha-kabfdjaf
    
    
class Post(models.Model): # Nombre de la tabla en la base de datos-
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=50)
    contenido = models.TextField(max_length=4000)
    fecha_creacion = models.DateField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    publicado = models.BooleanField(default=False)
    codigo = models.CharField(
        max_length=32,
        unique=True,
        default=generar_codigo
    )
    image = models.ImageField(
        upload_to="posts/", null=True, blank=True
    )

    def __str__(self):
        return f"Post: {self.titulo} de {self.autor}"
