# productos/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Producto
from .forms import ProductoForm

def es_admin_o_superusuario(user):
    return user.is_superuser or user.groups.filter(name='Administradores').exists()

@login_required
def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, "productos/lista_productos.html", {"productos": productos})

def inicio(request):
    return render(request, 'productos/inicio.html')

@user_passes_test(es_admin_o_superusuario)
def registrar_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_productos')
    else:
        form = ProductoForm()

    return render(request, 'productos/registrar_producto.html', {'form': form})