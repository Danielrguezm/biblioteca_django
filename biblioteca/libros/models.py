from django.db import models

# Create your models here.
class Libro(models.Model): # ⬅️ CÁMBIALO A SINGULAR: Libro
    # Clave primaria es automática (id)

    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    fecha_publicacion = models.DateField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.titulo} ({self.autor})"