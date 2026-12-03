"""Pruebas de las vistas de la aplicación de clientes."""

import pytest
from django.urls import reverse

pytestmark = pytest.mark.django_db


def test_veterinarios_muestra_el_equipo_medico(client):
    respuesta = client.get(reverse("veterinarios"))
    html = respuesta.content.decode()

    assert respuesta.status_code == 200
    assert "veterinarios.html" in [p.name for p in respuesta.templates]
    assert "Conoce a nuestros veterinarios" in html

    for nombre in ("Dra. Laura Martínez", "Dr. Andrés Rodríguez", "Dra. Camila Torres"):
        assert nombre in html

    assert "Medicina de caninos y felinos" in html
    assert "Cirugía veterinaria" in html
    assert "Animales exóticos" in html
