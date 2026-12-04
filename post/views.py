from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from post.models import Post


def home(request):
    return render(request, "post/index.html")

def post(request): # Vistas Basadas en Funciones.
    # post_list = [
    #     {"id": 1, "titulo": "Django", "autor": "Nicolas", "contenido": "blablablablabla"},
    #     {"id": 2, "titulo": "Python", "autor": "Matias", "contenido": "blablablablabla ----- Python"},
    #     {"id": 3, "titulo": "Java", "autor": "Nicolas", "contenido": "blablablablabla --- JAVA"},
    #     {"id": 4, "titulo": "C", "autor": "Matias", "contenido": "blablablablabla-- C"},
    # ]
    post_list = Post.objects.filter(publicado=True).order_by("-autor") # QuerySet([Post: Nico, Post: Matias, etc.]) // Post: Nico
    #post_list = Post.objects.filter(
        #contenido__icontains="python",
        #contenido__istartswith="Curso",
        #contenido__endswith="+",
        #__gt (Mayor que) / __gte (Mayor o igual que)
        #__lt (Menor que) / __lte(Menor o igual que)
        # fecha_modificacion__gte="2026-12-03 20:30:00",
        #publicado=True)
    no_publicado_list = Post.objects.filter(publicado=False)
    cantidad_de_post = Post.objects.filter(publicado=True).count()
    cantidad_no_publicados = Post.objects.filter(publicado=False).count()
    query = request.GET.get("buscar") # None, si no ingrese nada en el buscador
    if query is not None:
        post_list = post_list.filter(titulo__icontains=query)
        no_publicado_list = no_publicado_list.filter(titulo__icontains=query)

    return render(request, "post/post.html", {
        "posts": post_list,
        "cantidad": cantidad_de_post,
        "no_publicado_list": no_publicado_list,
        "cantidad_no_publicados": cantidad_no_publicados
    })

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
