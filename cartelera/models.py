from django.db import models

class Pelicula(models.Model):
    titulo = models.CharField(max_length=200)
    imagen = models.ImageField(upload_to='peliculas/')
    video = models.FileField(upload_to='videos/', blank=True, null=True)

    def __str__(self):
        return self.titulo
