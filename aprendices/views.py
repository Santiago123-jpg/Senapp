from django.shortcuts import render
from .models import Aprendiz

def aprendiz_list(request):
    aprendices = Aprendiz.objects.all()
    return render(request, 'aprendices/aprendiz_list.html', {'aprendices': aprendices})