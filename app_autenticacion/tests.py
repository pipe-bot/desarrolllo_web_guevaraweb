import pytest
from django.urls import reverse
#prueba carga del login
@pytest.mark.django_db
def test_el_login_carga(client):
    respuesta = client.get(reverse("autenticacion"))
    assert respuesta.status_code == 200
#clave incorrecta
@pytest.mark.django_db
def test_login_con_clave_mala_muestra_error(client):
    respuesta = client.post(reverse("autenticacion"), {"username": "nadie", "password": "mala"})
    assert "Usuario o contraseña incorrectos" in respuesta.content.decode()

#bienvenida protegida
@pytest.mark.django_db
def test_bienvenida_sin_sesion_manda_al_login(client):
    respuesta = client.get(reverse("bienvenida"))
    assert respuesta.status_code == 302

#redireccion del vendedor
@pytest.mark.django_db
def test_vendedor_va_a_su_panel(client, django_user_model):
    from django.contrib.auth.models import Group
    grupo = Group.objects.create(name="Vendedor")
    usuario = django_user_model.objects.create_user("vende", password="Clave12345*")
    usuario.groups.add(grupo)
    respuesta = client.post(reverse("autenticacion"), {"username": "vende", "password": "Clave12345*"})
    assert respuesta.url == reverse("panel_vendedor")

# vendedor bloqueado del panel admin
@pytest.mark.django_db
def test_vendedor_no_entra_al_panel_admin(client, django_user_model):
    usuario = django_user_model.objects.create_user("vende2", password="Clave12345*")
    client.force_login(usuario)
    respuesta = client.get(reverse("panel_administrador"))
    assert respuesta.status_code == 403    