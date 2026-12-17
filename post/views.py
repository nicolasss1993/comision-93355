from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from post.models import Post
from post.forms import PostModelForm
from django.contrib.auth.decorators import login_required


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

@login_required
def post_detail(request, codigo):
    post = get_object_or_404(Post, codigo=codigo)
    return render(request, "post/post_detail.html", {"post": post})

# CRUD
# C - create
# R - read
# U - update
# D - delete

# Metodos:
# GET - Pedir informacion
# POST - Crea informacion en la bd
# PUT - Modificar
# Delete - Eliminar, etc.
@login_required
def crear_post(request):
    if request.method == "POST":
        form = PostModelForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            form.save()
            return redirect("posts")
    
    form = PostModelForm()
    return render(request, "post/post_form.html", {"form": form})

@login_required
def post_eliminar(request, codigo):
    post = get_object_or_404(Post, codigo=codigo)
    
    if request.method == "POST":
        post.delete()
        return redirect("posts")

    return render(request, "post/post_confirm_delete.html", {"post": post})

@login_required
def post_editar(request, codigo):
    post = get_object_or_404(Post, codigo=codigo)
    
    if request.method == "POST":
        form = PostModelForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect("posts")
    
    form = PostModelForm(instance=post)
    return render(request, "post/post_form.html", {"form": form})
