from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.cache import never_cache

# Create your views here.


def autenticacion(request):
    if request.method == "POST":
        usuario = request.POST.get("username")
        clave = request.POST.get("password")
        user = authenticate(request, username=usuario, password=clave)
        if user is not None:
            login(request, user)
            # según el grupo del usuario, lo mando a su página
            if user.groups.filter(name="Administrador").exists():
                return redirect("panel_administrador")
            if user.groups.filter(name="Vendedor").exists():
                return redirect("panel_vendedor")
            if user.groups.filter(name="Cliente").exists():
                return redirect("panel_cliente")
            return redirect("bienvenida")
        return render(request, "app_autenticacion/autenticacion.html",
                      {"error": "Usuario o contraseña incorrectos", "username": usuario})
    return render(request, "app_autenticacion/autenticacion.html")

@never_cache
@login_required
# me sirve como guardian en la bienvenida este decorador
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

@never_cache
def cerrar_sesion(request):
    logout(request)
    return redirect("autenticacion")

