from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def autenticacion(request):
    if request.method == "POST":
        usuario = request.POST.get("username")
        clave = request.POST.get("password")
        user = authenticate(request, username=usuario, password=clave)
        if user is not None:
            login(request, user)
            return redirect("bienvenida")
        return render(request, "app_autenticacion/autenticacion.html", {"error": "Usuario o contraseña incorrectos"})
    return render(request, "app_autenticacion/autenticacion.html")

@login_required 
# me sirve como guardian en la bienvenida este decorador
def bienvenida(request):
    return render(request, "app_autenticacion/bienvenida.html")

def cerrar_sesion(request):
    logout(request)
    return redirect("autenticacion")
