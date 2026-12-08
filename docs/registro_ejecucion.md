# Registro de ejecución

<!-- AUTO:INICIO -->
## Ejecución

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-08 23:39:05 |
| Commit del código | 0564700 (sin cambios) |
| Python | 3.12.5 |
| Imágenes | drillfield-api/api:0.3 (healthy), drillfield-api/interfaz:0.1 (healthy) |

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| Interfaz web | real | contenedor drillfield-api/interfaz |
| API | real | contenedor drillfield-api/api |
| Recuperación | simulado | muestra local en memoria (cadena.py) |
| Modelo | simulado | ModeloSimulado, sin red ni clave |
| Catálogo de pruebas | simulado | CATALOGO_PRUEBAS en logica.py |
| Generador .docx | real | generar_informe_docx en logica.py |

## Resultados

- Escenarios: 14 de 14 cumplidos (por la interfaz).
- Pruebas automáticas: 55 pasan, 0 fallan.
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

Las 14 respuestas viajaron por la interfaz (`8080`), la red interna de Compose y la API (`8000`) con resultados idénticos entre corridas. La recuperación simulada por palabras clave cubre bien las variantes probadas, pero mostró fragilidad ante sinónimos no previstos (como `"evacuación de recortes"`) y riesgo de falsos positivos con términos genéricos como `"martillo"`.

## Qué no se probó

El modelo real de Gemini ni la búsqueda semántica real sobre ChromaDB con los informes `.docx` y planillas `.xlsx`: todas las respuestas documentales salen de `ModeloSimulado` y de la muestra en memoria. Tampoco se probó concurrencia de varios usuarios al mismo tiempo.

## Siguiente paso

Conectar la recuperación real con ChromaDB y el modelo Gemini sobre la muestra local no confidencial, y volver a ejecutar los 14 escenarios midiendo latencia y consistencia entre corridas.
