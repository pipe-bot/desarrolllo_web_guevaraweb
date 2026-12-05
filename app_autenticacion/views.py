from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.cache import never_cache

from .roles import panel_segun_grupos


def autenticacion(request):
    if request.method == "POST":
        usuario = request.POST.get("username")
        clave = request.POST.get("password")
        user = authenticate(request, username=usuario, password=clave)
        if user is not None:
            login(request, user)

            grupos = list(user.groups.values_list("name", flat=True))
            return redirect(panel_segun_grupos(grupos))
        return render(request, "app_autenticacion/autenticacion.html",
                      {"error": "Usuario o contraseña incorrectos", "username": usuario})
    return render(request, "app_autenticacion/autenticacion.html")


@never_cache
@login_required

def bienvenida(request):
    return render(request, "app_autenticacion/bienvenida.html")


@never_cache
@login_required
@permission_required("auth.view_user", raise_exception=True)
def panel_administrador(request):
    return render(request, "app_autenticacion/bienvenida.html", {"rol": "Administrador"})


@never_cache
@login_required
def panel_vendedor(request):
    return render(request, "app_autenticacion/bienvenida.html", {"rol": "Vendedor"})


@never_cache
@login_required
def panel_cliente(request):
    return render(request, "app_autenticacion/bienvenida.html", {"rol": "Cliente"})


def cerrar_sesion(request):
    logout(request)
    return redirect("autenticacion")