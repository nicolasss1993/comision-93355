from post.views import *
from django.urls import path


urlpatterns = [
    path("", home, name="principal"),
    path("contacto/", contacto, name="contacto"),
    path("test/", test, name="test"),
    path("post/", post, name="posts"),
    path("post_detail/<int:nro_post>", post, name="post_detail"),
]
