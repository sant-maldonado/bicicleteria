from django.db import models
from apps.bikes.models import Marca


class CategoriaAccesorio(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = 'Categoría de Accesorio'
        verbose_name_plural = 'Categorías de Accesorios'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Accesorio(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.ForeignKey(
        CategoriaAccesorio, on_delete=models.CASCADE, related_name='accesorios'
    )
    marca = models.ForeignKey(
        Marca, on_delete=models.CASCADE, related_name='accesorios'
    )
    imagen = models.ImageField(upload_to='accesorios/', blank=True, null=True)
    activo = models.BooleanField(default=True)
    destacado = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Accesorio'
        verbose_name_plural = 'Accesorios'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f'{self.marca} {self.nombre}'
