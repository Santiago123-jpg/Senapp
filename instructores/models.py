from django.db import models

class Instructor(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=20, unique=True)
    
    def __str__(self):
        return self.nombre