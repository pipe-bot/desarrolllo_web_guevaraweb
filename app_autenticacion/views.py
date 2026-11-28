from django.shortcuts import render
from django.contrib.auth import authenticate, login
# Create your views here.


def autenticacion(request):
    return render(request, "app_autenticacion/autenticacion.html")