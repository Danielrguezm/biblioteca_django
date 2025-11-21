# Archivo: libros/urls.py

from django.urls import path
from . import views

# Nombres de la aplicación (ayuda a Django a diferenciar URLs)
app_name = 'libros' 

urlpatterns = [
    # path(URL_vacía, función_index, nombre_de_la_url)
    path('', views.index, name='index'), 
]