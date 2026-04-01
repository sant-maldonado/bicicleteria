from django.contrib import admin
from .models import Categoria, Marca, Bicicleta


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'slug']
    prepopulated_fields = {'slug': ('nombre',)}
    search_fields = ['nombre']


@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'slug']
    prepopulated_fields = {'slug': ('nombre',)}
    search_fields = ['nombre']


@admin.register(Bicicleta)
class BicicletaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'marca', 'categoria', 'tipo', 'precio', 'stock', 'activa', 'destacada']
    list_filter = ['tipo', 'categoria', 'marca', 'activa', 'destacada']
    search_fields = ['nombre', 'descripcion', 'marca__nombre']
    list_editable = ['precio', 'stock', 'activa', 'destacada']
    list_per_page = 20
