import pytest
from django.urls import reverse

from cartelera.models import Pelicula
from conftest import CLAVE

pytestmark = [pytest.mark.integracion, pytest.mark.django_db]


@pytest.mark.parametrize(
    "grupo, panel",
    [("Administrador", "panel_administrador"), ("Vendedor", "panel_vendedor"),
     ("Cliente", "panel_cliente"), (None, "bienvenida")],
    ids=["admin", "vendedor", "cliente", "sin-grupo"],
)
def test_login_lleva_a_cada_panel(client, crear_usuario, grupo, panel):
    crear_usuario("persona", grupo)
    respuesta = client.post(reverse("autenticacion"), {"username": "persona", "password": CLAVE})
    assert respuesta.url == reverse(panel)


def test_panel_muestra_el_rol(cliente_vendedor):
    respuesta = cliente_vendedor.get(reverse("panel_vendedor"))
    assert "Vendedor" in respuesta.content.decode()


def test_guardar_y_ver_pelicula(cliente_admin, imagen_falsa):
    respuesta = cliente_admin.post(reverse("guardar_pelicula"), {"titulo": "Coco", "imagen": imagen_falsa})
    assert respuesta.url == reverse("ver_peliculas")
    assert Pelicula.objects.count() == 1
    cartelera = cliente_admin.get(reverse("ver_peliculas")).content.decode()
    assert "Coco" in cartelera


def test_cerrar_sesion(cliente_cliente):
    cliente_cliente.post(reverse("cerrar_sesion"))
    respuesta = cliente_cliente.get(reverse("bienvenida"))
    assert respuesta.status_code == 302
