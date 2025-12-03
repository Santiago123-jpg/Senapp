from django.shortcuts import render

from aprendices.models import Aprendiz
from instructores.models import Instructor
from programas.models import Programa

def dashboard(request):
    """Vista principal (Dashboard) para replicar el diseño de la imagen."""
    context = {
        'total_aprendices': Aprendiz.objects.count(),
        'total_instructores': Instructor.objects.count(),
        'total_programas': Programa.objects.count(),
        # Valores simulados para "Cursos"
        'total_cursos': 5, 
        'cursos_activos': 2,
    }
    return render(request, 'dashboard.html', context)