from django.contrib import admin
from .models import CategoriaRepuesto, Repuesto


@admin.register(CategoriaRepuesto)
class CategoriaRepuestoAdmin(admin.ModelAdmin):
    list_display = ['nombre']
    search_fields = ['nombre']


@admin.register(Repuesto)
class RepuestoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'marca', 'categoria', 'precio', 'stock', 'activo', 'destacado']
    list_filter = ['categoria', 'marca', 'activo', 'destacado']
    search_fields = ['nombre', 'descripcion', 'marca__nombre']
    list_editable = ['precio', 'stock', 'activo', 'destacado']
    list_per_page = 20
