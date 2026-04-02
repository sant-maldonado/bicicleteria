from django.urls import path
from . import views

app_name = 'repuestos'

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('<int:repuesto_id>/', views.detalle, name='detalle'),
]
