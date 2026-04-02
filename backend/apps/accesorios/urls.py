from django.urls import path
from . import views

app_name = 'accesorios'

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('<int:accesorio_id>/', views.detalle, name='detalle'),
]
