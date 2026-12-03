from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

def home(request):
    return render(request, "post/index.html")

def post(request): # Vistas Basadas en Funciones.
    post_list = [
        {"id": 1, "titulo": "Django", "autor": "Nicolas", "contenido": "blablablablabla"},
        {"id": 2, "titulo": "Python", "autor": "Matias", "contenido": "blablablablabla ----- Python"},
        {"id": 3, "titulo": "Java", "autor": "Nicolas", "contenido": "blablablablabla --- JAVA"},
        {"id": 4, "titulo": "C", "autor": "Matias", "contenido": "blablablablabla-- C"},
    ]
    return render(request, "post/post.html", { "posts": post_list})

def contacto(request):
    return HttpResponse("Página de contacto")

def test(request):
    ...
    lista = {
        "Hola": 1,
        "que": 2,
        "tal?":3
    }
    return JsonResponse(lista)

def post_detail(request, nro_post):
    post_str = f"El post que queres ver es el nro: {nro_post}"
    return HttpResponse(post_str)
