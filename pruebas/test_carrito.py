import pytest

from app_mascotas import carrito

IDS_ESPERADOS = {
    "collar-gps",
    "alimentador-inteligente",
    "camara-ptz",
    "disfraz-abejita",
    "kit-aseo",
}


@pytest.mark.parametrize(
    ("valor", "esperado"),
    [
        (0, "$ 0"),
        (999, "$ 999"),
        (1000, "$ 1.000"),
        (79900, "$ 79.900"),
        (1234567, "$ 1.234.567"),
    ],
)
def test_formato_precio_usa_puntos_de_miles(valor, esperado):
    assert carrito.formato_precio(valor) == esperado


def test_catalogo_tiene_los_productos_esperados():
    assert IDS_ESPERADOS.issubset(carrito.PRODUCTOS_POR_ID)

    ids = [producto["id"] for producto in carrito.PRODUCTOS]
    assert len(ids) == len(set(ids)), "Los ids de los productos deben ser únicos"


def test_agregar_producto_incrementa_la_cantidad_existente(sesion):
    sesion["carrito"] = {"collar-gps": 2}

    carrito.agregar_producto(sesion, "collar-gps", cantidad=3)

    assert sesion["carrito"]["collar-gps"] == 5


def test_agregar_producto_no_supera_el_maximo(sesion):
    sesion["carrito"] = {"collar-gps": 8}

    carrito.agregar_producto(sesion, "collar-gps", cantidad=5)

    assert sesion["carrito"]["collar-gps"] == carrito.MAX_CANTIDAD_POR_PRODUCTO


def test_cambiar_cantidad_suma_unidades(sesion):
    sesion["carrito"] = {"collar-gps": 2}

    carrito.cambiar_cantidad(sesion, "collar-gps", 2)

    assert sesion["carrito"]["collar-gps"] == 4
    assert sesion.modified is True


def test_cambiar_cantidad_resta_unidades(sesion):
    sesion["carrito"] = {"collar-gps": 3}

    carrito.cambiar_cantidad(sesion, "collar-gps", -2)

    assert sesion["carrito"]["collar-gps"] == 1


def test_cambiar_cantidad_elimina_el_producto_al_llegar_a_cero(sesion):
    sesion["carrito"] = {"collar-gps": 1}

    carrito.cambiar_cantidad(sesion, "collar-gps", -1)

    assert "collar-gps" not in sesion["carrito"]


def test_eliminar_producto_quita_solo_ese_producto(sesion):
    sesion["carrito"] = {"collar-gps": 2, "kit-aseo": 1}

    carrito.eliminar_producto(sesion, "collar-gps")

    assert sesion["carrito"] == {"kit-aseo": 1}
    assert sesion.modified is True
