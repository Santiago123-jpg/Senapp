from django.db import models

class Programa(models.Model):
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=10, unique=True)
    
    def __str__(self):
        return self.nombre