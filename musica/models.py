from django.db import models
from colorfield.fields import ColorField

class Musica(models.Model):
    titulo = models.CharField(max_length=100)
    imagem = models.ImageField(upload_to='imagens/')
    musica = models.FileField(upload_to='musicas/')
    corPrincipal = ColorField()
    corSecundaria = ColorField()

    def __str__(self):
        return self.titulo

