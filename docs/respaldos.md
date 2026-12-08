# Componentes de respaldo — DrillField API

Este documento registra cada componente de respaldo activo en el proyecto, cómo se activa, dónde se ve y cuándo se retira.

| Pieza real | Respaldo | Contrato | Activación | Visibilidad | Condición de retiro |
|---|---|---|---|---|---|
| `ModeloReal` (Gemini) | `ModeloRespaldo` (`servicio/respaldo.py`) | `generar(prompt: str) -> str` y atributo `nombre` | `MODELO=real` y `PERMITIR_RESPALDO=1` | `GET /salud` (`modelo_activo: "respaldo"`) y `docs/registro_ejecucion.md` | `CLIENTE_INTEGRADO = True` en `servicio/respaldo.py`, `GEMINI_API_KEY` configurada y las 3 pruebas de contrato de `ModeloReal` en `tests/parciales/test_respaldo.py` pasan sin omitirse. |

## Reglas del proyecto

1. **Nunca silencioso:** si `MODELO=real` y `PERMITIR_RESPALDO` no es `"1"`, el servicio falla explícitamente con HTTP `503` (`codigo: "modelo_no_disponible"`) tanto en `GET /salud` como en `POST /api/v1/chat`.
2. **Mismo contrato:** `ModeloSimulado`, `ModeloRespaldo` y `ModeloReal` comparten las mismas pruebas parametrizadas en `tests/parciales/test_respaldo.py`.
3. **Siempre visible:** `GET /salud` informa `modelo_activo` (`simulado`, `respaldo`, `real` o `ninguno`), y `registrar_ejecucion.py` lee ese valor en vivo desde la API al escribir `docs/registro_ejecucion.md`.
4. **Temporal:** el respaldo existe para no bloquear pruebas de extremo a extremo mientras se integra el cliente real de Gemini o no hay clave disponible; no reemplaza la validación final con el modelo real.
