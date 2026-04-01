from django.db import models
from django.utils.text import slugify


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    imagen = models.ImageField(upload_to='categorias/', blank=True, null=True)

    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['nombre']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre


class Marca(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    logo = models.ImageField(upload_to='marcas/', blank=True, null=True)

    class Meta:
        verbose_name = 'Marca'
        verbose_name_plural = 'Marcas'
        ordering = ['nombre']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre


class Bicicleta(models.Model):
    TIPO_CHOICES = [
        ('MTB', 'Montaña'),
        ('RUTA', 'Ruta'),
        ('URBANA', 'Urbana'),
        ('ELECTRICA', 'Eléctrica'),
        ('INFANTIL', 'Infantil'),
        ('BMX', 'BMX'),
        ('GRAVEL', 'Gravel'),
    ]

    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    categoria = models.ForeignKey(
        Categoria, on_delete=models.CASCADE, related_name='bicicletas'
    )
    marca = models.ForeignKey(
        Marca, on_delete=models.CASCADE, related_name='bicicletas'
    )
    imagen = models.ImageField(upload_to='bicicletas/', blank=True, null=True)
    imagen_2 = models.ImageField(upload_to='bicicletas/', blank=True, null=True)
    imagen_3 = models.ImageField(upload_to='bicicletas/', blank=True, null=True)
    activa = models.BooleanField(default=True)
    destacada = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Bicicleta'
        verbose_name_plural = 'Bicicletas'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f'{self.marca} {self.nombre}'

    @property
    def disponible(self):
        return self.stock > 0 and self.activa

    @property
    def precio_formateado(self):
        return f'${self.precio:,.2f}'
