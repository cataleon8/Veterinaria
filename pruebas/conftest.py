
import pytest


class SesionFalsa(dict):
    """es te funciona como diccionario que imita lo mínimo que usa el carrito de una sesión.

    Las funciones de ``app_mascotas.carrito`` solo necesitan ``get``,
    la asignación por clave y el atributo ``modified``.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.modified = False


@pytest.fixture
def sesion():
    """ es para devolver una sesión falsa y vacía, sin tocar la base de datos """
    return SesionFalsa()
