from django.contrib import admin
from .models import CategoriaAccesorio, Accesorio


@admin.register(CategoriaAccesorio)
class CategoriaAccesorioAdmin(admin.ModelAdmin):
    list_display = ['nombre']
    search_fields = ['nombre']


@admin.register(Accesorio)
class AccesorioAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'marca', 'categoria', 'precio', 'stock', 'activo', 'destacado']
    list_filter = ['categoria', 'marca', 'activo', 'destacado']
    search_fields = ['nombre', 'descripcion', 'marca__nombre']
    list_editable = ['precio', 'stock', 'activo', 'destacado']
    list_per_page = 20
