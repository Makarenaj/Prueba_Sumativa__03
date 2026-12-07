from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('comic/<int:pk>/', views.detalle, name='detalle'),
    path('reserva/<str:codigo>/', views.comprobante, name='comprobante'),
    path('registro/', views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(template_name='catalogo/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('mis-reservas/', views.mis_reservas, name='mis_reservas'),
]