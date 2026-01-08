from django.urls import path
from . import views

urlpatterns = [
    path('', views.calendario, name='calendario'),
    path('agregar/', views.agregar_encuentro, name='agregar_encuentro'),
    path("detalles/<int:id_encuentro>/", views.detalles_encuentro, name="detalles_encuentro"),
    path('editar/<int:id_encuentro>/', views.editar_encuentro, name='editar_encuentro'),
    path('eliminar/<int:id_encuentro>/', views.eliminar_encuentro, name='eliminar_encuentro'),
    path('ajax/cargar-equipos/', views.cargar_equipos, name='ajax_cargar_equipos'),
    path('notificar/', views.notificar_encuentro, name='notificar_encuentro'),
]
