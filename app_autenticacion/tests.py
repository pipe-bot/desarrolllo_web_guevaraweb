import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_el_login_carga(client):
    respuesta = client.get(reverse("autenticacion"))
    assert respuesta.status_code == 200

@pytest.mark.django_db
def test_login_con_clave_mala_muestra_error(client):
    respuesta = client.post(reverse("autenticacion"), {"username": "nadie", "password": "mala"})
    assert "Usuario o contraseña incorrectos" in respuesta.content.decode()


@pytest.mark.django_db
def test_bienvenida_sin_sesion_manda_al_login(client):
    respuesta = client.get(reverse("bienvenida"))
    assert respuesta.status_code == 302