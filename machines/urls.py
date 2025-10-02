from django.urls import path
from . import views

urlpatterns = [
    path('', views.machine_list, name='machine_list'),
    path('registrar/', views.register_usage, name='register_usage'),
    path('finalizar/', views.finalize_usage, name='finalize_usage'),
    path('historico/', views.usage_history, name='usage_history'),
]
