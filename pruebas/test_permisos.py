import pytest
from django.urls import reverse

pytestmark = [pytest.mark.permisos, pytest.mark.django_db]


@pytest.mark.parametrize(
    "ruta",
    ["bienvenida", "panel_administrador", "panel_vendedor", "panel_cliente", "guardar_pelicula"],
)
def test_sin_sesion_va_al_login(client, ruta):
    respuesta = client.get(reverse(ruta))
    assert respuesta.status_code == 302
    assert respuesta.url.startswith(reverse("autenticacion"))


def test_vendedor_no_entra_al_panel_admin(cliente_vendedor):
    assert cliente_vendedor.get(reverse("panel_administrador")).status_code == 403


def test_cliente_no_guarda_peliculas(cliente_cliente):
    assert cliente_cliente.get(reverse("guardar_pelicula")).status_code == 403


def test_cartelera_es_publica(client):
    assert client.get(reverse("ver_peliculas")).status_code == 200


def test_admin_si_entra_a_guardar(cliente_admin):
    assert cliente_admin.get(reverse("guardar_pelicula")).status_code == 200
