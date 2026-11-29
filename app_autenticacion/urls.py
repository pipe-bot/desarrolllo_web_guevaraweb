from django.urls import path
from . import views

urlpatterns = [
    path('', views.autenticacion, name='autenticacion'),
    path('bienvenida/', views.bienvenida, name='bienvenida'),
    path('administrador/', views.panel_administrador, name='panel_administrador'),
    path('vendedor/', views.panel_vendedor, name='panel_vendedor'),
    path('cliente/', views.panel_cliente, name='panel_cliente'),
    path('salir/', views.cerrar_sesion, name='cerrar_sesion'),
]