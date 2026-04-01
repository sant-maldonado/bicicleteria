from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('carrito/', views.carrito, name='carrito'),
    path('carrito/agregar/<int:bicicleta_id>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('carrito/eliminar/<int:bicicleta_id>/', views.eliminar_del_carrito, name='eliminar_del_carrito'),
    path('carrito/actualizar/<int:bicicleta_id>/', views.actualizar_cantidad, name='actualizar_cantidad'),
    path('checkout/', views.checkout, name='checkout'),
    path('confirmacion/<int:pedido_id>/', views.confirmacion, name='confirmacion'),
    path('historial/', views.historial, name='historial'),
    path('seguimiento/<int:pedido_id>/', views.seguimiento, name='seguimiento'),
]
