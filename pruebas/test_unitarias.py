import pytest

from app_autenticacion.roles import panel_segun_grupos
from cartelera.models import Pelicula
from cartelera.validaciones import (
    errores_de_titulo,
    es_imagen_permitida,
    es_video_permitido,
    extension_de,
    validar_pelicula,
)

pytestmark = pytest.mark.unitaria


@pytest.mark.parametrize(
    "grupos, panel",
    [
        (["Administrador"], "panel_administrador"),
        (["Vendedor"], "panel_vendedor"),
        (["Cliente"], "panel_cliente"),
        ([], "bienvenida"),
        (["Cliente", "Administrador"], "panel_administrador"),
        (["clientes"], "bienvenida"),
    ],
    ids=["admin", "vendedor", "cliente", "sin-grupo", "dos-grupos", "nombre-mal-escrito"],
)
def test_panel_segun_grupos(grupos, panel):
    assert panel_segun_grupos(grupos) == panel


@pytest.mark.parametrize(
    "nombre, esperado",
    [
        ("poster.jpg", True),
        ("poster.PNG", True),
        ("poster.webp", True),
        ("poster.gif", False),
        ("poster.pdf", False),
        ("poster", False),
    ],
)
def test_es_imagen_permitida(nombre, esperado):
    assert es_imagen_permitida(nombre) == esperado


@pytest.mark.parametrize(
    "nombre, esperado",
    [("trailer.mp4", True), ("trailer.webm", True), ("trailer.avi", False), ("virus.exe", False)],
)
def test_es_video_permitido(nombre, esperado):
    assert es_video_permitido(nombre) == esperado


def test_extension_en_minuscula():
    assert extension_de("Mi.Poster.JPEG") == ".jpeg"


def test_titulo_correcto_sin_errores():
    assert errores_de_titulo("Dragon Ball Z") == []


def test_titulo_solo_espacios():
    assert errores_de_titulo("    ") == ["El título es obligatorio."]


def test_limite_del_titulo():
    assert errores_de_titulo("x" * 200) == []
    assert errores_de_titulo("x" * 201) != []


def test_pelicula_valida_sin_errores():
    assert validar_pelicula("Toy Story", "poster.png", "trailer.mp4") == []


def test_video_es_opcional():
    assert validar_pelicula("Toy Story", "poster.png", None) == []


def test_junta_varios_errores():
    errores = validar_pelicula("", None, "trailer.avi")
    assert len(errores) == 3


def test_str_de_pelicula():
    assert str(Pelicula(titulo="Coco")) == "Coco"
