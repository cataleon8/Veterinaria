from urllib.parse import quote

from django.conf import settings

MAX_CANTIDAD_POR_PRODUCTO = 10
CLAVE_SESION = "carrito"


def formato_precio(valor):
    return "$ " + f"{int(valor):,}".replace(",", ".")


PRODUCTOS = [
    {
        "id": "collar-gps",
        "nombre": "Collar con geolocalización",
        "etiqueta": "Tecnología",
        "descripcion": (
            "Ubica a tu mascota en tiempo real desde tu celular. "
            "Ideal para paseos y aventuras."
        ),
        "precio": 189900,
        "imagen": "geolocalizador.jpg",
    },
    {
        "id": "alimentador-inteligente",
        "nombre": "Alimentador inteligente",
        "etiqueta": "Tecnología",
        "descripcion": (
            "Programa horarios y porciones desde tu teléfono para que "
            "nunca se salte una comida."
        ),
        "precio": 249900,
        "imagen": "dispensador_inteligente.jpg",
    },
    {
        "id": "camara-ptz",
        "nombre": "Cámara PTZ para interiores",
        "etiqueta": "Tecnología",
        "descripcion": (
            "Mira, escucha y habla con tu mascota estés donde estés. "
            "Visión nocturna y giro de 360°."
        ),
        "precio": 179900,
        "imagen": "camara_ptz.jpg",
    },
    {
        "id": "disfraz-abejita",
        "nombre": "Disfraz de abejita",
        "etiqueta": "Accesorios",
        "descripcion": (
            "Un disfraz suave y cómodo para las fotos, los paseos "
            "y las ocasiones especiales."
        ),
        "precio": 49900,
        "imagen": "disfraz_abejita.jpg",
    },
    {
        "id": "kit-aseo",
        "nombre": "Kit de aseo aromático",
        "etiqueta": "Cuidado",
        "descripcion": (
            "Shampoo, loción y polvos perfumados para dejar a tu "
            "mascota limpia, suave y con rico aroma."
        ),
        "precio": 79900,
        "imagen": "kit_baño.jpg",
    },
]

PRODUCTOS_POR_ID = {producto["id"]: producto for producto in PRODUCTOS}

for producto in PRODUCTOS:
    producto["precio_fmt"] = formato_precio(producto["precio"])
    producto["imagen_url"] = f"{settings.MEDIA_URL}{quote(producto['imagen'])}"


def obtener_resumen(session):
    """Lee el carrito de la sesión y calcula cantidades y totales."""
    guardado = session.get(CLAVE_SESION, {})

    items = []
    total = 0
    cantidad_total = 0

    for producto_id, cantidad in guardado.items():
        producto = PRODUCTOS_POR_ID.get(str(producto_id))

        if not producto:
            continue

        try:
            cantidad = int(cantidad)
        except (TypeError, ValueError):
            continue

        cantidad = min(max(cantidad, 0), MAX_CANTIDAD_POR_PRODUCTO)

        if cantidad == 0:
            continue

        subtotal = producto["precio"] * cantidad
        item = dict(producto)
        item["cantidad"] = cantidad
        item["subtotal"] = subtotal
        item["subtotal_fmt"] = formato_precio(subtotal)

        items.append(item)
        total += subtotal
        cantidad_total += cantidad

    return {
        "items": items,
        "total": total,
        "total_fmt": formato_precio(total),
        "cantidad_total": cantidad_total,
    }


def agregar_producto(session, producto_id, cantidad=1):
    """Agrega una unidad de un producto al carrito de la sesión."""
    producto = PRODUCTOS_POR_ID.get(producto_id)

    if not producto:
        return None

    carrito = session.get(CLAVE_SESION, {})
    actual = int(carrito.get(producto_id, 0))

    carrito[producto_id] = min(
        actual + cantidad,
        MAX_CANTIDAD_POR_PRODUCTO,
    )
    session[CLAVE_SESION] = carrito
    session.modified = True

    return producto


def cambiar_cantidad(session, producto_id, diferencia):
    """Suma o resta unidades. Si la cantidad llega a cero, elimina el producto."""
    carrito = session.get(CLAVE_SESION, {})

    if producto_id not in PRODUCTOS_POR_ID or producto_id not in carrito:
        return

    nueva_cantidad = int(carrito[producto_id]) + diferencia

    if nueva_cantidad <= 0:
        carrito.pop(producto_id, None)
    else:
        carrito[producto_id] = min(
            nueva_cantidad,
            MAX_CANTIDAD_POR_PRODUCTO,
        )

    session[CLAVE_SESION] = carrito
    session.modified = True


def eliminar_producto(session, producto_id):
    carrito = session.get(CLAVE_SESION, {})

    if producto_id in carrito:
        carrito.pop(producto_id)
        session[CLAVE_SESION] = carrito
        session.modified = True


def vaciar_carrito(session):
    session[CLAVE_SESION] = {}
    session.modified = True
