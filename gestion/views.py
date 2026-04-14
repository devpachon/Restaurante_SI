from django.shortcuts import render

from .models import Cliente, Empleado, Mesa, Plato, Orden, Factura


def inicio(request):
    total_clientes = Cliente.objects.count()
    total_empleados = Empleado.objects.count()
    total_mesas = Mesa.objects.count()
    total_platos = Plato.objects.count()
    total_ordenes = Orden.objects.count()
    total_facturas = Factura.objects.count()

    context = {
        'total_clientes': total_clientes,
        'total_empleados': total_empleados,
        'total_mesas': total_mesas,
        'total_platos': total_platos,
        'total_ordenes': total_ordenes,
        'total_facturas': total_facturas,
    }
    return render(request, 'gestion/inicio.html', context)


def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'gestion/clientes.html', {'clientes': clientes})


def lista_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'gestion/empleados.html', {'empleados': empleados})


def lista_mesas(request):
    mesas = Mesa.objects.all()
    return render(request, 'gestion/mesas.html', {'mesas': mesas})


def lista_platos(request):
    platos = Plato.objects.all()
    return render(request, 'gestion/platos.html', {'platos': platos})


def lista_ordenes(request):
    ordenes = Orden.objects.all()
    return render(request, 'gestion/ordenes.html', {'ordenes': ordenes})


def lista_facturas(request):
    facturas = Factura.objects.all()
    return render(request, 'gestion/facturas.html', {'facturas': facturas})
