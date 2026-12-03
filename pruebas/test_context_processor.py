"""Pruebas del context processor que alimenta el contador del carrito."""

from django.test import RequestFactory

from app_mascotas.context_processors import carrito as contexto_carrito


def crear_peticion(sesion):
    peticion = RequestFactory().get("/")
    peticion.session = sesion
    return peticion


def test_contador_del_carrito_es_cero_sin_productos(sesion):
    contexto = contexto_carrito(crear_peticion(sesion))

    assert contexto == {"carrito_cantidad": 0}


def test_contador_del_carrito_suma_las_cantidades(sesion):
    sesion["carrito"] = {"collar-gps": 2, "kit-aseo": 1}

    contexto = contexto_carrito(crear_peticion(sesion))

    assert contexto == {"carrito_cantidad": 3}



