# productos/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from . import views

urlpatterns = [
    path('', views.lista_productos, name='lista_productos'),
    path('inicio/', views.inicio, name='inicio'),  # opción de inicio
    path('nuevo/', views.registrar_producto, name='registrar_producto'),
    path('login/', auth_views.LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page=reverse_lazy('inicio')),
        name='logout'
    ),
]
