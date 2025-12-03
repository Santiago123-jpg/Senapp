# aprendices/urls.py
from django.urls import path
from . import views

app_name = 'aprendices'
urlpatterns = [
    path('lista/', views.aprendiz_list, name='lista'),
]