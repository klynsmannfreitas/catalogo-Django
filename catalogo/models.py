from django.db import models

# Create your models here.
class Produto(models.Model):
    nome = models.TextField()
    preco = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)