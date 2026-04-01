from django.contrib import admin
from .models import Pedido, DetallePedido


class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 0
    readonly_fields = ['bicicleta', 'cantidad', 'precio_unitario', 'subtotal']


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'fecha', 'estado', 'total', 'cantidad_items']
    list_filter = ['estado', 'fecha']
    search_fields = ['usuario__username', 'usuario__email', 'id']
    list_editable = ['estado']
    inlines = [DetallePedidoInline]
    list_per_page = 20


@admin.register(DetallePedido)
class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ['pedido', 'bicicleta', 'cantidad', 'precio_unitario', 'subtotal']
    list_filter = ['pedido__estado']
