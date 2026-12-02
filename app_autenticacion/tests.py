import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_el_login_carga(client):
    respuesta = client.get(reverse("autenticacion"))
    assert respuesta.status_code == 200