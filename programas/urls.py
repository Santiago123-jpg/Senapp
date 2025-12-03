# programas/urls.py
from django.urls import path
from . import views

app_name = 'programas'
urlpatterns = [
    path('lista/', views.programa_list, name='lista'),
]