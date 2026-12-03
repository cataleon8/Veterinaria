# Evidencia de la aplicación de PYTEST en mi proyecto VETERINARIA

Comando general para ejecutar todas las pruebas:

`python -m pytest pruebas -v`


---

## `test_carrito.py`

### 1. Qué se está probando: `test_formato_precio_usa_puntos_de_miles`

Verifica que `formato_precio` agregue el símbolo `$` y use puntos como separador de miles.

`python -m pytest pruebas/test_carrito.py::test_formato_precio_usa_puntos_de_miles -v`

**Evidencia:**

![](evidencias/image1.png)
---

### 2. Qué se está probando: `test_catalogo_tiene_los_productos_esperados`

Verifica que el catálogo contenga los productos esperados y que no haya identificadores repetidos.

`python -m pytest pruebas/test_carrito.py::test_catalogo_tiene_los_productos_esperados -v`

**Evidencia:**

![](evidencias/image2.png)


### 3. Qué se está probando: `test_agregar_producto_incrementa_la_cantidad_existente`

Verifica que agregar un producto que ya está en el carrito incremente su cantidad.

`python -m pytest "pruebas/test_carrito.py::test_agregar_producto_incrementa_la_cantidad_existente -v`

**Evidencia:**

![](evidencias/image3.png)

---

### 4. Qué se está probando: `test_agregar_producto_no_supera_el_maximo`

Verifica que la cantidad de un producto no supere el máximo de 10 unidades al agregarlo.

`python -m pytest pruebas/test_carrito.py::test_agregar_producto_no_supera_el_maximo -v`

**Evidencia:**

![](evidencias/image4.png)
---


### 5. Qué se está probando: `test_cambiar_cantidad_suma_unidades`

Verifica que `cambiar_cantidad` sume correctamente unidades a un producto existente.

`python -m pytest pruebas/test_carrito.py::test_cambiar_cantidad_suma_unidades -v`

**Evidencia:**

![](evidencias/image5.png)

---

### 6. Qué se está probando: `test_cambiar_cantidad_resta_unidades`

Verifica que `cambiar_cantidad` reste correctamente unidades a un producto existente.

`python -m pytest pruebas/test_carrito.py::test_cambiar_cantidad_resta_unidades -v`

**Evidencia:**

![](evidencias/image6.png)
---

### 7. Qué se está probando: `test_cambiar_cantidad_elimina_el_producto_al_llegar_a_cero`

Verifica que un producto se elimine del carrito cuando su cantidad llega a cero.

`python -m pytest pruebas/test_carrito.py::test_cambiar_cantidad_elimina_el_producto_al_llegar_a_cero -v`

**Evidencia:**

![](evidencias/image7.png)

---

### 8. Qué se está probando: `test_eliminar_producto_quita_solo_ese_producto`

Verifica que eliminar un producto quite únicamente ese producto y conserve los demás.

`python -m pytest pruebas/test_carrito.py::test_eliminar_producto_quita_solo_ese_producto -v`

**Evidencia:**

![](evidencias/image8.png)

---

## `test_vistas_mascotas.py`

Comando para ejecutar todo el archivo:

`python -m pytest pruebas/test_vistas_mascotas.py -v`

### 9. Qué se está probando: `test_inicio_muestra_el_catalogo_de_productos`

Verifica que la página de inicio responda correctamente y muestre todos los productos del catálogo.

`python -m pytest pruebas/test_vistas_mascotas.py::test_inicio_muestra_el_catalogo_de_productos -v`

**Evidencia:**

![](evidencias/image9.png)
---

### 10. Qué se está probando: `test_inicio_refleja_las_cantidades_del_carrito`

Verifica que el inicio muestre las cantidades de productos que ya están en el carrito y el contador del navbar.

`python -m pytest pruebas/test_vistas_mascotas.py::test_inicio_refleja_las_cantidades_del_carrito -v`

**Evidencia:**

![](evidencias/image10.png)

---

### 11. Qué se está probando: `test_paginas_informativas_responden_correctamente`

Verifica que las páginas de adopción y citas respondan con estado 200 y usen su plantilla y contenido esperados.

`python -m pytest pruebas/test_vistas_mascotas.py::test_paginas_informativas_responden_correctamente -v`

**Evidencia:**

![](evidencias/image11.png)
---


### 12. Qué se está probando: `test_citas_incluye_los_campos_del_formulario`

Verifica que el formulario de citas incluya los campos de mascota, servicio, fecha y hora.

`python -m pytest pruebas/test_vistas_mascotas.py::test_citas_incluye_los_campos_del_formulario -v`

**Evidencia:**

![](evidencias/image12.png)

---

### 13. Qué se está probando: `test_carrito_vacio_muestra_el_estado_inicial`

Verifica que un carrito sin productos muestre el mensaje de carrito vacío.

`python -m pytest pruebas/test_vistas_mascotas.py::test_carrito_vacio_muestra_el_estado_inicial -v`

**Evidencia:**

![](evidencias/image13.png)

---

### 14. Qué se está probando: `test_carrito_muestra_productos_y_totales`

Verifica que el carrito muestre los productos agregados, sus cantidades y el total calculado.

`python -m pytest pruebas/test_vistas_mascotas.py::test_carrito_muestra_productos_y_totales -v`

**Evidencia:**

![](evidencias/image14.png)

---

### 15. Qué se está probando: `test_agregar_al_carrito_guarda_el_producto_y_redirige`

Verifica que agregar un producto lo guarde en la sesión y redirija al inicio con el ancla de productos.

`python -m pytest pruebas/test_vistas_mascotas.py::test_agregar_al_carrito_guarda_el_producto_y_redirige -v`

**Evidencia:**

![](evidencias/image15.png)

---

### 16. Qué se está probando: `test_agregar_al_carrito_muestra_mensaje_de_exito`

Verifica que al agregar un producto se muestre el mensaje de éxito correspondiente.

`python -m pytest pruebas/test_vistas_mascotas.py::test_agregar_al_carrito_muestra_mensaje_de_exito -v`

**Evidencia:**

![](evidencias/image16.png)

---


### 17. Qué se está probando: `test_sumar_producto_incrementa_la_cantidad`

Verifica que la acción de sumar incremente la cantidad y redirija al carrito.

`python -m pytest pruebas/test_vistas_mascotas.py::test_sumar_producto_incrementa_la_cantidad -v`

**Evidencia:**

![](evidencias/image17.png)

---

### 18. Qué se está probando: `test_restar_producto_desde_una_unidad_lo_elimina`

Verifica que restar una unidad a un producto con cantidad 1 lo elimine del carrito.

`python -m pytest pruebas/test_vistas_mascotas.py::test_restar_producto_desde_una_unidad_lo_elimina -v`

**Evidencia:**

![](evidencias/image18.png)

---

### 19. Qué se está probando: `test_eliminar_producto_lo_quita_del_carrito`

Verifica que la acción de eliminar quite el producto seleccionado y conserve los demás.

`python -m pytest pruebas/test_vistas_mascotas.py::test_eliminar_producto_lo_quita_del_carrito -v`

**Evidencia:**

![](evidencias/image19.png)

---

### 20. Qué se está probando: `test_vaciar_carrito_lo_deja_vacio`

Verifica que la acción de vaciar deje el carrito sin productos y redirija al carrito.

`python -m pytest pruebas/test_vistas_mascotas.py::test_vaciar_carrito_lo_deja_vacio -v`

**Evidencia:**

![](evidencias/image20.png)

---

### 21. Qué se está probando: `test_las_acciones_del_carrito_solo_aceptan_post`

Verifica que las acciones de agregar, sumar, restar, eliminar y vaciar rechacen peticiones GET con estado 405.

`python -m pytest pruebas/test_vistas_mascotas.py::test_las_acciones_del_carrito_solo_aceptan_post -v`

**Evidencia:**

![](evidencias/image21.png)


---

### 22. Qué se está probando: `test_veterinarios_muestra_el_equipo_medico`

Verifica que la página de veterinarios muestre el equipo médico y sus especialidades.

`python -m pytest pruebas/test_vistas_clientes.py::test_veterinarios_muestra_el_equipo_medico -v`

**Evidencia:**

![](evidencias/image22.png)

---

## `test_urls.py`

Comando para ejecutar todo el archivo:

`python -m pytest pruebas/test_urls.py -v`

### 23. Qué se está probando: `test_reverse_devuelve_la_ruta_esperada`

Verifica que cada nombre de URL genere la ruta correcta, incluidas las rutas del carrito y de clientes.

`python -m pytest pruebas/test_urls.py::test_reverse_devuelve_la_ruta_esperada -v`

**Evidencia:**

![](evidencias/image23.png)

---

### 24. Qué se está probando: `test_resolve_apunta_a_la_vista_correcta`

Verifica que cada ruta resuelva a la vista y al nombre de URL esperados.

`python -m pytest pruebas/test_urls.py::test_resolve_apunta_a_la_vista_correcta -v`

**Evidencia:**

![](evidencias/image24.png)

---

## `test_context_processor.py`

Comando para ejecutar todo el archivo:

`python -m pytest pruebas/test_context_processor.py -v`

### 25. Qué se está probando: `test_contador_del_carrito_es_cero_sin_productos`

Verifica que el contador del carrito sea cero cuando no hay productos.

`python -m pytest "pruebas/test_context_processor.py::test_contador_del_carrito_es_cero_sin_productos -v`

**Evidencia:**

![](evidencias/image25.png)

---

### 26. Qué se está probando: `test_contador_del_carrito_suma_las_cantidades`

Verifica que el contador del carrito sume las cantidades de todos los productos.

`python -m pytest pruebas/test_context_processor.py::test_contador_del_carrito_suma_las_cantidades -v`

**Evidencia:**

![](evidencias/image26.png)

---

## `test_demo_sin_base.py`

Comando para ejecutar todo el archivo:

`python -m pytest pruebas/test_demo_sin_base.py -v`

![](evidencias/image28.png)

### 27. Qué se está probando: `test_contar_usuarios`

Verifica que la base de datos de prueba inicie sin usuarios registrados.

`python -m pytest pruebas/test_demo_sin_base.py::test_contar_usuarios -v`

**Evidencia:**

![](evidencias/image_last.png)

