PANELES_POR_GRUPO = [
    ("Administrador", "panel_administrador"),
    ("Vendedor", "panel_vendedor"),
    ("Cliente", "panel_cliente"),
]


def panel_segun_grupos(nombres_de_grupos):
    for grupo, panel in PANELES_POR_GRUPO:
        if grupo in nombres_de_grupos:
            return panel
    return "bienvenida"
