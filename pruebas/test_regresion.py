import pytest
from django.urls import reverse

pytestmark = [pytest.mark.regresion, pytest.mark.django_db]


def test_sin_sesion_termina_en_el_login_y_no_en_404(client):
    respuesta = client.get(reverse("bienvenida"), follow=True)
    assert respuesta.status_code == 200
    assert "username" in respuesta.content.decode()


def test_paneles_no_se_guardan_en_el_navegador(cliente_admin):
    respuesta = cliente_admin.get(reverse("panel_administrador"))
    assert "no-store" in respuesta["Cache-Control"]
