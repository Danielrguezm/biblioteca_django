from django.contrib import admin
from .models import Libro  # IMPORTAR el modelo Libro

# Registra tu modelo para que aparezca en el panel /admin
admin.site.register(Libro)