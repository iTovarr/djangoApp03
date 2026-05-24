from django.urls import path
from . import views

urlpatterns = [
    path('pregunta/nueva/', views.crear_pregunta, name='crear_pregunta'),
    path('opcion/nueva/', views.crear_opcion, name='crear_opcion'),
    path('resultados/', views.resultados, name='resultados'),
]
