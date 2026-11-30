# Registro del ensayo funcional

- **Fecha:** 2026-11-30
- **Encontrado:** 
  1. `TabError: inconsistent use of tabs and spaces in indentation` en la línea 42 al llamar `coincidencias = detectar_inyeccion(d.page_content)`.
  2. El paso inicial de indexación en `Chroma` corre en memoria sin salida directa a consola, ejecutando el flujo a través de los pasos 2, 3 y 4.
- **Corregido:** Estandarización de indentación a 4 espacios consistentes en todo el archivo `ensayo_gate2.py`.
- **Resultado tras la corrección:** Pipeline completo corre sin errores (`exit code 0`). Las trazas JSON estructuradas correlacionan correctamente cada llamada (`consulta_recibida`, `documentos_recuperados`, `consumo_llm`) mediante su respectivo `trace_id`, la respuesta final cita la fuente (`manual.pdf`), se detecta y bloquea el contexto inyectado sospechoso devolviendo la respuesta segura alternativa, y se confirma el aislamiento del `trace_id` (quedando en `None` fuera del ciclo de consulta).
