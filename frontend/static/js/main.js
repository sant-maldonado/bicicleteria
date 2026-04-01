/* BiciShop - JavaScript */

document.addEventListener('DOMContentLoaded', function() {

    // Agregar al carrito con AJAX
    document.querySelectorAll('.btn-agregar-carrito').forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const url = this.getAttribute('data-url');
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]')?.value ||
                              getCookie('csrftoken');

            fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken,
                    'X-Requested-With': 'XMLHttpRequest',
                    'Content-Type': 'application/json',
                },
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    actualizarContadorCarrito(data.total_items);
                    mostrarToast('Producto agregado al carrito');
                    animarBoton(this);
                }
            })
            .catch(error => {
                console.error('Error:', error);
            });
        });
    });

    // Auto-submit del formulario de filtros al cambiar selects
    document.querySelectorAll('.filter-sidebar select').forEach(function(select) {
        select.addEventListener('change', function() {
            this.closest('form').submit();
        });
    });

    // Actualizar cantidad en carrito
    document.querySelectorAll('.cantidad-input').forEach(function(input) {
        input.addEventListener('change', function() {
            const form = this.closest('form');
            if (form) {
                form.submit();
            }
        });
    });

    // Contador del carrito al cargar la pagina
    const contadorGuardado = sessionStorage.getItem('carrito_contador');
    if (contadorGuardado) {
        actualizarContadorCarrito(parseInt(contadorGuardado));
    }
});

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

function actualizarContadorCarrito(cantidad) {
    const contador = document.getElementById('carrito-contador');
    if (contador) {
        contador.textContent = cantidad;
        sessionStorage.setItem('carrito_contador', cantidad);

        if (cantidad > 0) {
            contador.style.display = 'inline';
        } else {
            contador.style.display = 'none';
        }
    }
}

function mostrarToast(mensaje) {
    const toastContainer = document.getElementById('toast-container') || crearToastContainer();

    const toast = document.createElement('div');
    toast.className = 'toast align-items-center text-white bg-success border-0 show';
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">
                <i class="bi bi-check-circle me-2"></i>${mensaje}
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;

    toastContainer.appendChild(toast);

    setTimeout(function() {
        toast.classList.remove('show');
        setTimeout(function() {
            toast.remove();
        }, 300);
    }, 3000);
}

function crearToastContainer() {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
    container.style.zIndex = '9999';
    document.body.appendChild(container);
    return container;
}

function animarBoton(btn) {
    btn.classList.add('btn-success');
    btn.innerHTML = '<i class="bi bi-check"></i> Agregado';
    setTimeout(function() {
        btn.classList.remove('btn-success');
        btn.innerHTML = '<i class="bi bi-cart-plus"></i> Agregar';
    }, 1500);
}
