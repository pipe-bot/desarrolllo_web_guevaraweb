# GuevaraWeb

Cuadernos 6 y 7 de Django: login, logout, grupos, permisos, archivos estáticos y cartelera de películas.

## Cómo correrlo

python -m venv Vdesarrolloweb
Vdesarrolloweb\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

## Para probarlo

En `/admin/` crear los grupos `Administrador`, `Vendedor` y `Cliente`. Al grupo Administrador darle los permisos "Can view user" y "Can add pelicula", y crear un usuario en cada grupo. Luego entrar en `http://127.0.0.1:8000/`.

## Cartelera

- `/cartelera/guardar_pelicula/`: solo el administrador guarda películas (título, imagen y video opcional).
- `/cartelera/ver_peliculas/`: cualquiera puede ver las películas.
- El logo está en `static/img/` y sale en todas las plantillas.