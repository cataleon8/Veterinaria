from .carrito import obtener_resumen


def carrito(request):
    """Expone la cantidad de productos del carrito a todas las plantillas."""
    resumen = obtener_resumen(request.session)
    return {"carrito_cantidad": resumen["cantidad_total"]}
