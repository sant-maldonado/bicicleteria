from django.urls import path
from . import views

app_name = 'bikes'

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('bicicleta/<int:bicicleta_id>/', views.detalle, name='detalle'),
]
