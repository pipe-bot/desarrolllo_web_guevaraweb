from django.urls import path
from . import views #importo las vistas 


urlpatterns = [
    path("",views.autenticacion,name="autenticacion"),
    path('bienvenida/', views.bienvenida, name='bienvenida'),
    path("salir/",views.cerrar_sesion, name= "cerrar_sesion"),
]