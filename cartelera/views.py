from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.cache import never_cache

from .models import Pelicula
from .validaciones import validar_pelicula


@never_cache
@login_required
@permission_required("cartelera.add_pelicula", raise_exception=True)
def guardar_pelicula(request):
    if request.method == "POST":
        titulo = (request.POST.get("titulo") or "").strip()
        imagen = request.FILES.get("imagen")
        video = request.FILES.get("video")
        errores = validar_pelicula(
            titulo,
            imagen.name if imagen else None,
            video.name if video else None,
        )
        if not errores:
            Pelicula.objects.create(titulo=titulo, imagen=imagen, video=video)
            return redirect("ver_peliculas")
        return render(request, "cartelera/guardar_pelicula.html",
                      {"error": " ".join(errores), "titulo": titulo})
    return render(request, "cartelera/guardar_pelicula.html")


@never_cache
def ver_peliculas(request):
    peliculas = Pelicula.objects.all()
    return render(request, "cartelera/ver_peliculas.html", {"peliculas": peliculas})
