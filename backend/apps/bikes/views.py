from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Bicicleta, Categoria, Marca
from .forms import FiltroBicicletaForm


def catalogo(request):
    bicicletas = Bicicleta.objects.filter(activa=True).select_related('categoria', 'marca')
    form = FiltroBicicletaForm(request.GET)

    if form.is_valid():
        tipo = form.cleaned_data.get('tipo')
        categoria = form.cleaned_data.get('categoria')
        marca = form.cleaned_data.get('marca')
        precio_min = form.cleaned_data.get('precio_min')
        precio_max = form.cleaned_data.get('precio_max')
        busqueda = form.cleaned_data.get('busqueda')

        if tipo:
            bicicletas = bicicletas.filter(tipo=tipo)
        if categoria:
            bicicletas = bicicletas.filter(categoria=categoria)
        if marca:
            bicicletas = bicicletas.filter(marca=marca)
        if precio_min is not None:
            bicicletas = bicicletas.filter(precio__gte=precio_min)
        if precio_max is not None:
            bicicletas = bicicletas.filter(precio__lte=precio_max)
        if busqueda:
            bicicletas = bicicletas.filter(
                Q(nombre__icontains=busqueda) |
                Q(descripcion__icontains=busqueda) |
                Q(marca__nombre__icontains=busqueda)
            )

    paginator = Paginator(bicicletas, 12)
    page = request.GET.get('page')
    bicicletas_paginadas = paginator.get_page(page)

    categorias = Categoria.objects.all()
    marcas = Marca.objects.all()
    destacadas = Bicicleta.objects.filter(destacada=True, activa=True)[:4]

    context = {
        'bicicletas': bicicletas_paginadas,
        'categorias': categorias,
        'marcas': marcas,
        'destacadas': destacadas,
        'form': form,
    }
    return render(request, 'bikes/catalogo.html', context)


def detalle(request, bicicleta_id):
    bicicleta = get_object_or_404(
        Bicicleta.objects.select_related('categoria', 'marca'),
        id=bicicleta_id,
        activa=True
    )
    relacionadas = Bicicleta.objects.filter(
        categoria=bicicleta.categoria,
        activa=True
    ).exclude(id=bicicleta.id)[:4]

    context = {
        'bicicleta': bicicleta,
        'relacionadas': relacionadas,
    }
    return render(request, 'bikes/detalle.html', context)
