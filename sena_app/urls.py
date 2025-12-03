"""
URL configuration for sena_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# sena_app/urls.py
from django.contrib import admin
from django.urls import path, include
from . import views 

# Importa la vista que acabamos de crear

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'), # Página principal
    
    # Rutas para las aplicaciones
    path('aprendices/', include('aprendices.urls')),
    path('instructores/', include('instructores.urls')),
    path('programas/', include('programas.urls')),
]
