from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from apps.bikes.models import Bicicleta
from .models import Pedido, DetallePedido
from .forms import CheckoutForm


def _get_carrito(session):
    return session.get('carrito', {})


def _guardar_carrito(session, carrito):
    session['carrito'] = carrito
    session.modified = True


def carrito(request):
    carrito_data = _get_carrito(request.session)
    bicicletas_ids = carrito_data.keys()
    bicicletas = Bicicleta.objects.filter(id__in=bicicletas_ids)

    items = []
    total = 0
    for bicicleta in bicicletas:
        cantidad = carrito_data.get(str(bicicleta.id), 0)
        subtotal = bicicleta.precio * cantidad
        total += subtotal
        items.append({
            'bicicleta': bicicleta,
            'cantidad': cantidad,
            'subtotal': subtotal,
        })

    context = {
        'items': items,
        'total': total,
    }
    return render(request, 'orders/carrito.html', context)


def agregar_al_carrito(request, bicicleta_id):
    if request.method != 'POST':
        return redirect('orders:carrito')

    bicicleta = get_object_or_404(Bicicleta, id=bicicleta_id, activa=True)
    carrito_data = _get_carrito(request.session)

    key = str(bicicleta.id)
    cantidad_actual = carrito_data.get(key, 0)

    if cantidad_actual >= bicicleta.stock:
        messages.warning(request, f'No hay más stock disponible de {bicicleta.nombre}.')
    else:
        carrito_data[key] = cantidad_actual + 1
        _guardar_carrito(request.session, carrito_data)
        messages.success(request, f'{bicicleta.nombre} agregado al carrito.')

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cantidad': carrito_data.get(key, 0),
            'total_items': sum(carrito_data.values()),
        })

    return redirect('orders:carrito')


def eliminar_del_carrito(request, bicicleta_id):
    if request.method != 'POST':
        return redirect('orders:carrito')

    carrito_data = _get_carrito(request.session)
    key = str(bicicleta_id)

    if key in carrito_data:
        del carrito_data[key]
        _guardar_carrito(request.session, carrito_data)

    return redirect('orders:carrito')


def actualizar_cantidad(request, bicicleta_id):
    if request.method != 'POST':
        return redirect('orders:carrito')

    bicicleta = get_object_or_404(Bicicleta, id=bicicleta_id)
    cantidad = int(request.POST.get('cantidad', 1))
    carrito_data = _get_carrito(request.session)
    key = str(bicicleta.id)

    if cantidad <= 0:
        carrito_data.pop(key, None)
    elif cantidad > bicicleta.stock:
        cantidad = bicicleta.stock
        carrito_data[key] = cantidad
        messages.warning(request, f'Stock máximo: {bicicleta.stock}.')
    else:
        carrito_data[key] = cantidad

    _guardar_carrito(request.session, carrito_data)
    return redirect('orders:carrito')


@login_required
def checkout(request):
    carrito_data = _get_carrito(request.session)

    if not carrito_data:
        messages.warning(request, 'Tu carrito está vacío.')
        return redirect('orders:carrito')

    bicicletas_ids = carrito_data.keys()
    bicicletas = Bicicleta.objects.filter(id__in=bicicletas_ids)

    items = []
    total = 0
    for bicicleta in bicicletas:
        cantidad = carrito_data.get(str(bicicleta.id), 0)
        subtotal = bicicleta.precio * cantidad
        total += subtotal
        items.append({
            'bicicleta': bicicleta,
            'cantidad': cantidad,
            'subtotal': subtotal,
        })

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.usuario = request.user
            pedido.total = total
            pedido.save()

            for item in items:
                DetallePedido.objects.create(
                    pedido=pedido,
                    bicicleta=item['bicicleta'],
                    cantidad=item['cantidad'],
                    precio_unitario=item['bicicleta'].precio,
                )
                item['bicicleta'].stock -= item['cantidad']
                item['bicicleta'].save(update_fields=['stock'])

            _guardar_carrito(request.session, {})

            messages.success(request, f'Pedido #{pedido.id} creado exitosamente.')
            return redirect('orders:confirmacion', pedido_id=pedido.id)
    else:
        form = CheckoutForm()
        if hasattr(request.user, 'perfil'):
            perfil = request.user.perfil
            form.fields['direccion_envio'].initial = perfil.direccion
            form.fields['ciudad_envio'].initial = perfil.ciudad
            form.fields['codigo_postal_envio'].initial = perfil.codigo_postal

    context = {
        'form': form,
        'items': items,
        'total': total,
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def confirmacion(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    return render(request, 'orders/confirmacion.html', {'pedido': pedido})


@login_required
def historial(request):
    pedidos = Pedido.objects.filter(usuario=request.user).prefetch_related('items__bicicleta')
    return render(request, 'orders/historial.html', {'pedidos': pedidos})


@login_required
def seguimiento(request, pedido_id):
    pedido = get_object_or_404(
        Pedido.objects.prefetch_related('items__bicicleta'),
        id=pedido_id,
        usuario=request.user
    )

    estados_orden = ['PENDIENTE', 'CONFIRMADO', 'EN_PROCESO', 'ENVIADO', 'ENTREGADO']
    try:
        indice_actual = estados_orden.index(pedido.estado)
    except ValueError:
        indice_actual = -1

    context = {
        'pedido': pedido,
        'estados': estados_orden,
        'indice_actual': indice_actual,
    }
    return render(request, 'orders/seguimiento.html', context)
