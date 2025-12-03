# instructores/urls.py
from django.urls import path
from . import views

app_name = 'instructores'
urlpatterns = [
    path('lista/', views.instructor_list, name='lista'),
]