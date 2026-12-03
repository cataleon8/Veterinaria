from django.urls import path
from . import views

urlpatterns = [
    path('registro/', views.registro, name='registro_clientes'),
    path('veterinarios/', views.veterinarios, name='veterinarios')
]