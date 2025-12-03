from django.shortcuts import render
from .models import Programa

# programas/views.py

def programa_list(request):
    programas = Programa.objects.all()
    # Confirma que el nombre del archivo es correcto aquí:
    return render(request, 'programas/programa_list.html', {'programas': programas})
    