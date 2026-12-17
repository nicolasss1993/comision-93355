from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from accounts.models import Perfil
from accounts.forms import *


def registro(request):
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        
        if form.is_valid():
            user = form.save()
            Perfil.objects.create(user=user)
            return redirect("login")
    else:
        form = RegistroUsuarioForm()
    
    return render(request, "accounts/registro.html", {"form": form})

@login_required
def perfil(request):
    perfil, creado = Perfil.objects.get_or_create(user=request.user)
    return render(request, "accounts/perfil.html", {"perfil": perfil})

@login_required
def editar_perfil(request):
    perfil, creado = Perfil.objects.get_or_create(user=request.user)
    
    if request.method == "POST":
        form = PerfilForm(request.POST, request.FILES, instance=perfil)
        
        if form.is_valid():
            form.save()
            return redirect("perfil")
    else:
        form = PerfilForm(instance=perfil)
        
    return render(request, "accounts/editar_perfil.html", {"form": form})
