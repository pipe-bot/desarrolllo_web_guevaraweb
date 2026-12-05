import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from cartelera.models import Pelicula

pytestmark = [pytest.mark.validacion, pytest.mark.django_db]


def test_guardar_sin_imagen(cliente_admin):
    respuesta = cliente_admin.post(reverse("guardar_pelicula"), {"titulo": "Coco"})
    assert "La imagen es obligatoria." in respuesta.content.decode()
    assert Pelicula.objects.count() == 0


def test_guardar_sin_titulo(cliente_admin, imagen_falsa):
    respuesta = cliente_admin.post(reverse("guardar_pelicula"), {"titulo": "   ", "imagen": imagen_falsa})
    assert "El título es obligatorio." in respuesta.content.decode()
    assert Pelicula.objects.count() == 0


def test_imagen_con_extension_no_permitida(cliente_admin):
    pdf = SimpleUploadedFile("poster.pdf", b"%PDF-1.4", content_type="application/pdf")
    respuesta = cliente_admin.post(reverse("guardar_pelicula"), {"titulo": "Coco", "imagen": pdf})
    assert "La imagen debe ser JPG, PNG o WEBP." in respuesta.content.decode()
    assert Pelicula.objects.count() == 0


def test_video_con_extension_no_permitida(cliente_admin, imagen_falsa):
    exe = SimpleUploadedFile("trailer.exe", b"MZ", content_type="application/octet-stream")
    respuesta = cliente_admin.post(
        reverse("guardar_pelicula"), {"titulo": "Coco", "imagen": imagen_falsa, "video": exe}
    )
    assert "El video debe ser MP4 o WEBM." in respuesta.content.decode()
    assert Pelicula.objects.count() == 0


def test_login_con_campos_vacios(client):
    respuesta = client.post(reverse("autenticacion"), {"username": "", "password": ""})
    assert "Usuario o contraseña incorrectos" in respuesta.content.decode()
