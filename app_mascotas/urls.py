from django.urls import path

from . import views

urlpatterns = [
    path("adopcion/", views.adopcion, name="adopcion"),
    path("citas/", views.citas, name="citas"),
    path("carrito/", views.ver_carrito, name="carrito"),
    path(
        "carrito/agregar/<slug:producto_id>/",
        views.agregar_al_carrito,
        name="agregar_al_carrito",
    ),
    path(
        "carrito/<slug:producto_id>/sumar/",
        views.sumar_producto,
        name="sumar_producto",
    ),
    path(
        "carrito/<slug:producto_id>/restar/",
        views.restar_producto,
        name="restar_producto",
    ),
    path(
        "carrito/<slug:producto_id>/eliminar/",
        views.eliminar_producto,
        name="eliminar_producto",
    ),
    path("carrito/vaciar/", views.vaciar_carrito, name="vaciar_carrito"),
]
