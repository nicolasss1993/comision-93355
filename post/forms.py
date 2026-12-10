from django.forms import ModelForm, Form
from django.core.exceptions import ValidationError
from django import forms
from post.models import Post


class PostModelForm(ModelForm):
    class Meta:
        model = Post
        fields = ("titulo", "autor", "contenido", "publicado", "image") # Le digo QUE QUIERO EN EL FORM
        # exclude = ("fecha_creacion", "fecha_modificacion", "codigo") # Le digo QUE QUIERO EXCLUIR DEL FORM
        labels = {
            "publicado": "Publicar ahora?"
        }
        # help_texts = {
        #     "titulo": "El titulo del post."
        # }
        error_messages = {
            "contenido": {"required": "El post no puede estar vacio."}
        }
        widgets = {
            "contenido": forms.Textarea(attrs={"rows": 4}),
        }
        
    def clean_contenido(self):
        contenido = self.cleaned_data["contenido"]
        if len(contenido) <= 20:
            raise ValidationError("El cotenido debe tener mas de 20 caracteres.")
        return contenido
        
        # def clean(self):
            