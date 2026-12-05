import io

import pytest
from django.contrib.auth.models import Group, Permission
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image

CLAVE = "ClaveDePrueba123*"


@pytest.fixture(autouse=True)
def media_temporal(settings, tmp_path):


    settings.MEDIA_ROOT = tmp_path


@pytest.fixture
def grupos(db):
    administrador = Group.objects.create(name="Administrador")
    administrador.permissions.add(
        Permission.objects.get(codename="view_user"),
        Permission.objects.get(codename="add_pelicula"),
    )
    return {
        "Administrador": administrador,
        "Vendedor": Group.objects.create(name="Vendedor"),
        "Cliente": Group.objects.create(name="Cliente"),
    }


@pytest.fixture
def crear_usuario(django_user_model, grupos):
    def _crear(nombre, grupo=None):
        usuario = django_user_model.objects.create_user(nombre, password=CLAVE)
        if grupo:
            usuario.groups.add(grupos[grupo])
        return usuario
    return _crear


@pytest.fixture
def cliente_admin(client, crear_usuario):
    client.force_login(crear_usuario("admin_prueba", "Administrador"))
    return client


@pytest.fixture
def cliente_vendedor(client, crear_usuario):
    client.force_login(crear_usuario("vendedor_prueba", "Vendedor"))
    return client


@pytest.fixture
def cliente_cliente(client, crear_usuario):
    client.force_login(crear_usuario("cliente_prueba", "Cliente"))
    return client


@pytest.fixture
def imagen_falsa():
    archivo = io.BytesIO()
    Image.new("RGB", (10, 15), (200, 16, 46)).save(archivo, "PNG")
    return SimpleUploadedFile("poster.png", archivo.getvalue(), content_type="image/png")
