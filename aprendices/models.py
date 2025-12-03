from django.db import models

class Aprendiz(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=20, unique=True)
    # Importante: Depende del modelo Programa en otra app
    programa = models.ForeignKey('programas.Programa', on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.nombre