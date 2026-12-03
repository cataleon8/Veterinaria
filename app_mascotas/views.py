from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from . import carrito


def inicio(request):
    resumen = carrito.obtener_resumen(request.session)
    cantidades = {item["id"]: item["cantidad"] for item in resumen["items"]}

    productos = []
    for producto in carrito.PRODUCTOS:
        producto = dict(producto)
        producto["en_carrito"] = cantidades.get(producto["id"], 0)
        productos.append(producto)

    return render(request, "inicio.html", {"productos": productos})


def adopcion(request):
    return render(request, "adopcion.html")


def citas(request):
    return render(request, "citas.html")


def ver_carrito(request):
    resumen = carrito.obtener_resumen(request.session)
    return render(request, "carrito.html", {"resumen": resumen})


@require_POST
def agregar_al_carrito(request, producto_id):
    producto = carrito.agregar_producto(request.session, producto_id)

    if producto:
        messages.success(
            request,
            f"¡{producto['nombre']} se añadió al carrito!",
        )
    else:
        messages.error(request, "No encontramos ese producto.")

    return redirect(f"{reverse('inicio')}#productos")


@require_POST
def sumar_producto(request, producto_id):
    carrito.cambiar_cantidad(request.session, producto_id, 1)
    return redirect("carrito")


@require_POST
def restar_producto(request, producto_id):
    carrito.cambiar_cantidad(request.session, producto_id, -1)
    return redirect("carrito")


@require_POST
def eliminar_producto(request, producto_id):
    carrito.eliminar_producto(request.session, producto_id)
    return redirect("carrito")


@require_POST
def vaciar_carrito(request):
    carrito.vaciar_carrito(request.session)
    return redirect("carrito")
