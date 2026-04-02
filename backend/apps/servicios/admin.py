from django.contrib import admin
from .models import Servicio


@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'duracion', 'activo', 'destacado']
    list_filter = ['activo', 'destacado']
    search_fields = ['nombre', 'descripcion']
    list_editable = ['precio', 'activo', 'destacado']
    list_per_page = 20
