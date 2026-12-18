# Registro de ejecución

<!-- AUTO:INICIO -->
## Ejecución

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-18 01:16:57 |
| Commit del código | 7a944a9 (sin cambios) |
| Python | 3.12.5 |
| Imágenes | drillfield-api/api:0.4 (healthy), drillfield-api/interfaz:0.1 (healthy) |

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| Interfaz web | real | contenedor drillfield-api/interfaz |
| API | real | contenedor drillfield-api/api |
| Recuperación | simulado | muestra local en memoria (cadena.py) |
| Catálogo de pruebas | simulado | CATALOGO_PRUEBAS en logica.py |
| Generador .docx | real | generar_informe_docx en logica.py |
| Modelo | respaldo | ModeloRespaldo por falta del modelo real (ver docs/respaldos.md) |

## Resultados

- Escenarios: 14 de 14 cumplidos (por la interfaz).
- Pruebas automáticas: 159 pasan, 0 fallan.
- Ajustes: 4 iteraciones, 3 conservadas (ver docs/bitacora_ajustes.md).

| Escenario | Categoría | Resultado |
|---|---|---|
| E-01 | frecuente | pasa |
| E-02 | frecuente | pasa |
| E-03 | variante | pasa |
| E-04 | variante | pasa |
| E-05 | variante | pasa |
| E-06 | variante | pasa |
| E-07 | compuesta | pasa |
| E-08 | fuera de alcance | pasa |
| E-09 | fuera de alcance | pasa |
| E-10 | sin mezcla | pasa |
| E-11 | error esperado | pasa |
| E-12 | error esperado | pasa |
| E-13 | control | pasa |
| E-14 | control | pasa |
<!-- AUTO:FIN -->

## Qué se observó

Las 14 respuestas viajaron por la interfaz (`8080`), la red interna de Compose y la API (`8000`) en el primer intento y con resultados repetibles entre corridas. La recuperación simulada por palabras clave cubre bien las variantes probadas, pero depende de sinónimos explícitos (como `"evacuación de recortes"`): una forma nueva de redactar la consulta exigiría otra iteración.

## Qué no se probó

El modelo real. Esta ejecución corrió con el componente de respaldo del modelo (`ModeloRespaldo`), porque el cliente real de Gemini aún no está integrado; las 14 respuestas no demuestran cómo se comporta Gemini. Tampoco se probó la búsqueda semántica real sobre ChromaDB con los informes `.docx` y planillas `.xlsx`, ni concurrencia de varios usuarios a la vez.

## Siguiente paso

Integrar el cliente real de Gemini, poner `CLIENTE_INTEGRADO` en `True` en `servicio/respaldo.py` y volver a ejecutar los 14 escenarios sin `PERMITIR_RESPALDO` para retirar el respaldo.
