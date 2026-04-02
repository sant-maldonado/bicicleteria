from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Accesorio, CategoriaAccesorio
from apps.bikes.models import Marca
from .forms import FiltroAccesorioForm


def catalogo(request):
    accesorios = Accesorio.objects.filter(activo=True).select_related('categoria', 'marca')
    form = FiltroAccesorioForm(request.GET)

    if form.is_valid():
        categoria = form.cleaned_data.get('categoria')
        marca = form.cleaned_data.get('marca')
        precio_min = form.cleaned_data.get('precio_min')
        precio_max = form.cleaned_data.get('precio_max')
        busqueda = form.cleaned_data.get('busqueda')

        if categoria:
            accesorios = accesorios.filter(categoria=categoria)
        if marca:
            accesorios = accesorios.filter(marca=marca)
        if precio_min is not None:
            accesorios = accesorios.filter(precio__gte=precio_min)
        if precio_max is not None:
            accesorios = accesorios.filter(precio__lte=precio_max)
        if busqueda:
            accesorios = accesorios.filter(
                Q(nombre__icontains=busqueda) |
                Q(descripcion__icontains=busqueda) |
                Q(marca__nombre__icontains=busqueda)
            )

    paginator = Paginator(accesorios, 12)
    page = request.GET.get('page')
    accesorios_paginados = paginator.get_page(page)

    categorias = CategoriaAccesorio.objects.all()
    marcas = Marca.objects.filter(accesorios__isnull=False).distinct()
    destacados = Accesorio.objects.filter(destacado=True, activo=True)[:4]

    context = {
        'accesorios': accesorios_paginados,
        'categorias': categorias,
        'marcas': marcas,
        'destacados': destacados,
        'form': form,
    }
    return render(request, 'accesorios/catalogo.html', context)


def detalle(request, accesorio_id):
    accesorio = get_object_or_404(Accesorio, id=accesorio_id, activo=True)
    relacionados = Accesorio.objects.filter(
        categoria=accesorio.categoria, activo=True
    ).exclude(id=accesorio.id)[:4]

    context = {
        'accesorio': accesorio,
        'relacionados': relacionados,
    }
    return render(request, 'accesorios/detalle.html', context)
