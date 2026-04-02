from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Repuesto, CategoriaRepuesto
from apps.bikes.models import Marca
from .forms import FiltroRepuestoForm


def catalogo(request):
    repuestos = Repuesto.objects.filter(activo=True).select_related('categoria', 'marca')
    form = FiltroRepuestoForm(request.GET)

    if form.is_valid():
        categoria = form.cleaned_data.get('categoria')
        marca = form.cleaned_data.get('marca')
        precio_min = form.cleaned_data.get('precio_min')
        precio_max = form.cleaned_data.get('precio_max')
        busqueda = form.cleaned_data.get('busqueda')

        if categoria:
            repuestos = repuestos.filter(categoria=categoria)
        if marca:
            repuestos = repuestos.filter(marca=marca)
        if precio_min is not None:
            repuestos = repuestos.filter(precio__gte=precio_min)
        if precio_max is not None:
            repuestos = repuestos.filter(precio__lte=precio_max)
        if busqueda:
            repuestos = repuestos.filter(
                Q(nombre__icontains=busqueda) |
                Q(descripcion__icontains=busqueda) |
                Q(marca__nombre__icontains=busqueda)
            )

    paginator = Paginator(repuestos, 12)
    page = request.GET.get('page')
    repuestos_paginados = paginator.get_page(page)

    categorias = CategoriaRepuesto.objects.all()
    marcas = Marca.objects.filter(repuestos__isnull=False).distinct()
    destacados = Repuesto.objects.filter(destacado=True, activo=True)[:4]

    context = {
        'repuestos': repuestos_paginados,
        'categorias': categorias,
        'marcas': marcas,
        'destacados': destacados,
        'form': form,
    }
    return render(request, 'repuestos/catalogo.html', context)


def detalle(request, repuesto_id):
    repuesto = get_object_or_404(Repuesto, id=repuesto_id, activo=True)
    relacionados = Repuesto.objects.filter(
        categoria=repuesto.categoria, activo=True
    ).exclude(id=repuesto.id)[:4]

    context = {
        'repuesto': repuesto,
        'relacionados': relacionados,
    }
    return render(request, 'repuestos/detalle.html', context)
