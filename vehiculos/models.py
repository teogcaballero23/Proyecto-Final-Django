from django.db import models
from ckeditor.fields import RichTextField
from django.contrib.auth.models import User

class Prototipo(models.Model):
    titulo = models.CharField(max_length=100)

    descripcion = RichTextField()

    imagen = models.ImageField(upload_to='prototipos/', null=True, blank=True)

    fecha_creacion = models.DateField(auto_now_add=True)

    creador = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.titulo