from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Servicio
from .forms import FiltroServicioForm


def catalogo(request):
    servicios = Servicio.objects.filter(activo=True)
    form = FiltroServicioForm(request.GET)

    if form.is_valid():
        precio_min = form.cleaned_data.get('precio_min')
        precio_max = form.cleaned_data.get('precio_max')
        busqueda = form.cleaned_data.get('busqueda')

        if precio_min is not None:
            servicios = servicios.filter(precio__gte=precio_min)
        if precio_max is not None:
            servicios = servicios.filter(precio__lte=precio_max)
        if busqueda:
            servicios = servicios.filter(
                Q(nombre__icontains=busqueda) |
                Q(descripcion__icontains=busqueda)
            )

    paginator = Paginator(servicios, 12)
    page = request.GET.get('page')
    servicios_paginados = paginator.get_page(page)

    destacados = Servicio.objects.filter(destacado=True, activo=True)[:4]

    context = {
        'servicios': servicios_paginados,
        'destacados': destacados,
        'form': form,
    }
    return render(request, 'servicios/catalogo.html', context)


def detalle(request, servicio_id):
    servicio = get_object_or_404(Servicio, id=servicio_id, activo=True)
    relacionados = Servicio.objects.filter(activo=True).exclude(id=servicio.id)[:4]

    context = {
        'servicio': servicio,
        'relacionados': relacionados,
    }
    return render(request, 'servicios/detalle.html', context)
