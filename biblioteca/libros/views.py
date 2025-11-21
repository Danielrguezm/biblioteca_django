# Archivo: libros/views.py

from django.shortcuts import render
from .models import Libro 

def index(request):
    """
    Muestra una lista de todos los libros.
    """
    # Obtiene todos los objetos Libro de la base de datos
    todos_los_libros = Libro.objects.all() 
    
    # Define el contexto para pasar los datos a la plantilla
    context = {
        'libros': todos_los_libros
    }
    
    # Renderiza la plantilla 'libros/index.html' con los datos
    return render(request, 'libros/index.html', context)