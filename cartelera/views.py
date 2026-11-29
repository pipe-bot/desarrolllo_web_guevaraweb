from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Pelicula


@login_required
@permission_required("cartelera.add_pelicula", raise_exception=True)
def guardar_pelicula(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        imagen = request.FILES.get("imagen")
        video = request.FILES.get("video")
        if titulo and imagen:
            Pelicula.objects.create(titulo=titulo, imagen=imagen, video=video)
            return redirect("ver_peliculas")
        return render(request, "cartelera/guardar_pelicula.html",
                      {"error": "El título y la imagen son obligatorios", "titulo": titulo})
    return render(request, "cartelera/guardar_pelicula.html")


def ver_peliculas(request):
    peliculas = Pelicula.objects.all()
    return render(request, "cartelera/ver_peliculas.html", {"peliculas": peliculas})

