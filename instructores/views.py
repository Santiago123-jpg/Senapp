from django.shortcuts import render
from .models import Instructor

def instructor_list(request):
    instructores = Instructor.objects.all()
    return render(request, 'instructores/instructor_list.html', {'instructores': instructores})