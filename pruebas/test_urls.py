"""Pruebas de resolución de las rutas del proyecto."""

import pytest
from django.urls import resolve, reverse

from app_clientes import views as clientes_views
from app_mascotas import views as mascotas_views


@pytest.mark.parametrize(
    ("nombre_url", "kwargs", "ruta_esperada"),
    [
        ("inicio", {}, "/"),
        ("adopcion", {}, "/mascotas/adopcion/"),
        ("citas", {}, "/mascotas/citas/"),
        ("carrito", {}, "/mascotas/carrito/"),
        (
            "agregar_al_carrito",
            {"producto_id": "collar-gps"},
            "/mascotas/carrito/agregar/collar-gps/",
        ),
        (
            "sumar_producto",
            {"producto_id": "collar-gps"},
            "/mascotas/carrito/collar-gps/sumar/",
        ),
        (
            "restar_producto",
            {"producto_id": "collar-gps"},
            "/mascotas/carrito/collar-gps/restar/",
        ),
        (
            "eliminar_producto",
            {"producto_id": "collar-gps"},
            "/mascotas/carrito/collar-gps/eliminar/",
        ),
        ("vaciar_carrito", {}, "/mascotas/carrito/vaciar/"),
        ("registro_clientes", {}, "/clientes/registro/"),
        ("veterinarios", {}, "/clientes/veterinarios/"),
    ],
)
def test_reverse_devuelve_la_ruta_esperada(nombre_url, kwargs, ruta_esperada):
    assert reverse(nombre_url, kwargs=kwargs) == ruta_esperada


@pytest.mark.parametrize(
    ("ruta", "vista", "nombre_url"),
    [
        ("/", mascotas_views.inicio, "inicio"),
        ("/mascotas/adopcion/", mascotas_views.adopcion, "adopcion"),
        ("/mascotas/citas/", mascotas_views.citas, "citas"),
        ("/mascotas/carrito/", mascotas_views.ver_carrito, "carrito"),
        (
            "/mascotas/carrito/agregar/collar-gps/",
            mascotas_views.agregar_al_carrito,
            "agregar_al_carrito",
        ),
        (
            "/clientes/registro/",
            clientes_views.registro,
            "registro_clientes",
        ),
        (
            "/clientes/veterinarios/",
            clientes_views.veterinarios,
            "veterinarios",
        ),
    ],
)
def test_resolve_apunta_a_la_vista_correcta(ruta, vista, nombre_url):
    coincidencia = resolve(ruta)

    assert coincidencia.func is vista
    assert coincidencia.url_name == nombre_url
