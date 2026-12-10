from post.views import *
from django.urls import path


urlpatterns = [
    path("", home, name="principal"),
    path("contacto/", contacto, name="contacto"),
    path("test/", test, name="test"),
    path("post/", post, name="posts"),
    path("post_detail/<str:codigo>", post_detail, name="post_detail"),
    path("post_crear/", crear_post, name="crear_post"),
    path("post/delete/<str:codigo>", post_eliminar, name="eliminar_post"),
    path("post/update/<str:codigo>", post_editar, name="editar_post"),
]
