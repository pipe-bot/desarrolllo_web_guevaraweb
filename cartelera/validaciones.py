import os

EXTENSIONES_IMAGEN = {".jpg", ".jpeg", ".png", ".webp"}
EXTENSIONES_VIDEO = {".mp4", ".webm"}
LARGO_MAXIMO_TITULO = 200


def extension_de(nombre_archivo):
    return os.path.splitext(nombre_archivo or "")[1].lower()


def es_imagen_permitida(nombre_archivo):
    return extension_de(nombre_archivo) in EXTENSIONES_IMAGEN


def es_video_permitido(nombre_archivo):
    return extension_de(nombre_archivo) in EXTENSIONES_VIDEO


def errores_de_titulo(titulo):
    titulo = (titulo or "").strip()
    if not titulo:
        return ["El título es obligatorio."]
    if len(titulo) > LARGO_MAXIMO_TITULO:
        return [f"El título no puede pasar de {LARGO_MAXIMO_TITULO} caracteres."]
    return []


def validar_pelicula(titulo, nombre_imagen, nombre_video=None):
    errores = errores_de_titulo(titulo)
    if not nombre_imagen:
        errores.append("La imagen es obligatoria.")
    elif not es_imagen_permitida(nombre_imagen):
        errores.append("La imagen debe ser JPG, PNG o WEBP.")
    if nombre_video and not es_video_permitido(nombre_video):
        errores.append("El video debe ser MP4 o WEBM.")
    return errores
