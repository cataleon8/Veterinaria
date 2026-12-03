"""Pruebas de las vistas y los flujos de la tienda de mascotas."""

import pytest
from django.urls import reverse

from app_mascotas import carrito

pytestmark = pytest.mark.django_db


def guardar_carrito(client, contenido):
    """Guarda un carrito directamente en la sesión del cliente de pruebas."""
    sesion = client.session
    sesion["carrito"] = contenido
    sesion.save()


def test_inicio_muestra_el_catalogo_de_productos(client):
    respuesta = client.get(reverse("inicio"))
    html = respuesta.content.decode()

    assert respuesta.status_code == 200
    assert "inicio.html" in [plantilla.name for plantilla in respuesta.templates]

    productos = respuesta.context["productos"]
    assert len(productos) == len(carrito.PRODUCTOS)
    assert {producto["id"] for producto in productos} == set(carrito.PRODUCTOS_POR_ID)
    assert all(producto["en_carrito"] == 0 for producto in productos)
    assert respuesta.context["carrito_cantidad"] == 0

    for producto in carrito.PRODUCTOS:
        assert producto["nombre"] in html


def test_inicio_refleja_las_cantidades_del_carrito(client):
    guardar_carrito(client, {"collar-gps": 2, "kit-aseo": 1})

    respuesta = client.get(reverse("inicio"))

    productos = {producto["id"]: producto for producto in respuesta.context["productos"]}
    assert productos["collar-gps"]["en_carrito"] == 2
    assert productos["kit-aseo"]["en_carrito"] == 1
    assert respuesta.context["carrito_cantidad"] == 3


@pytest.mark.parametrize(
    ("nombre_url", "plantilla", "texto"),
    [
        ("adopcion", "adopcion.html", "Encuentra a tu nuevo mejor amigo"),
        ("citas", "citas.html", "Programa una cita médica"),
    ],
)
def test_paginas_informativas_responden_correctamente(
    client, nombre_url, plantilla, texto
):
    respuesta = client.get(reverse(nombre_url))

    assert respuesta.status_code == 200
    assert plantilla in [p.name for p in respuesta.templates]
    assert texto in respuesta.content.decode()


def test_citas_incluye_los_campos_del_formulario(client):
    respuesta = client.get(reverse("citas"))
    html = respuesta.content.decode()

    for campo in ("nombre_mascota", "servicio", "fecha", "hora"):
        assert f'name="{campo}"' in html


def test_carrito_vacio_muestra_el_estado_inicial(client):
    respuesta = client.get(reverse("carrito"))

    assert respuesta.status_code == 200
    assert "carrito.html" in [p.name for p in respuesta.templates]
    assert respuesta.context["resumen"]["items"] == []
    assert "Tu carrito está vacío" in respuesta.content.decode()


def test_carrito_muestra_productos_y_totales(client):
    guardar_carrito(client, {"collar-gps": 2, "kit-aseo": 1})

    respuesta = client.get(reverse("carrito"))
    resumen = respuesta.context["resumen"]
    html = respuesta.content.decode()

    assert resumen["cantidad_total"] == 3
    assert resumen["total"] == 459700
    assert len(resumen["items"]) == 2

    assert "Collar con geolocalización" in html
    assert "Kit de aseo aromático" in html
    assert "$ 459.700" in html
    assert "Resumen de compra" in html


def test_agregar_al_carrito_guarda_el_producto_y_redirige(client):
    url = reverse("agregar_al_carrito", args=["collar-gps"])

    respuesta = client.post(url)

    assert respuesta.status_code == 302
    assert respuesta.url == f"{reverse('inicio')}#productos"
    assert client.session["carrito"] == {"collar-gps": 1}


def test_agregar_al_carrito_muestra_mensaje_de_exito(client):
    url = reverse("agregar_al_carrito", args=["kit-aseo"])

    respuesta = client.post(url, follow=True)

    assert respuesta.status_code == 200
    assert "Kit de aseo aromático se añadió al carrito" in respuesta.content.decode()


def test_sumar_producto_incrementa_la_cantidad(client):
    guardar_carrito(client, {"collar-gps": 2})

    respuesta = client.post(reverse("sumar_producto", args=["collar-gps"]))

    assert respuesta.status_code == 302
    assert respuesta.url == reverse("carrito")
    assert client.session["carrito"]["collar-gps"] == 3


def test_restar_producto_desde_una_unidad_lo_elimina(client):
    guardar_carrito(client, {"collar-gps": 1})

    respuesta = client.post(reverse("restar_producto", args=["collar-gps"]))

    assert respuesta.status_code == 302
    assert respuesta.url == reverse("carrito")
    assert "collar-gps" not in client.session["carrito"]


def test_eliminar_producto_lo_quita_del_carrito(client):
    guardar_carrito(client, {"collar-gps": 2, "kit-aseo": 1})

    respuesta = client.post(reverse("eliminar_producto", args=["collar-gps"]))

    assert respuesta.status_code == 302
    assert client.session["carrito"] == {"kit-aseo": 1}


def test_vaciar_carrito_lo_deja_vacio(client):
    guardar_carrito(client, {"collar-gps": 2, "kit-aseo": 1})

    respuesta = client.post(reverse("vaciar_carrito"))

    assert respuesta.status_code == 302
    assert respuesta.url == reverse("carrito")
    assert client.session["carrito"] == {}


@pytest.mark.parametrize(
    ("nombre_url", "args"),
    [
        ("agregar_al_carrito", ("collar-gps",)),
        ("sumar_producto", ("collar-gps",)),
        ("restar_producto", ("collar-gps",)),
        ("eliminar_producto", ("collar-gps",)),
        ("vaciar_carrito", ()),
    ],
)
def test_las_acciones_del_carrito_solo_aceptan_post(client, nombre_url, args):
    respuesta = client.get(reverse(nombre_url, args=args))

    assert respuesta.status_code == 405
