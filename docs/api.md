# Referencia de la API — DrillField API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: http://127.0.0.1:8000

## GET /salud

Comprobar el servicio.

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 503 | El modelo no esta disponible. |

**Campos de la respuesta**

| Campo | Significado |
|-------|-------------|
| `estado` | ok si hay un modelo que pueda responder; error si no. |
| `modelo_activo` | Modelo que atiende ahora: simulado, real o respaldo. Con estado error, ninguno. |
| `entorno` | Valor de ENTORNO: desarrollo o produccion. |
| `modelo` | configurado si hay GEMINI_API_KEY; sin clave si no. |
| `motivo` | Solo con estado error: por que no hay modelo. |

**Ejemplos**

#### E-01. El servicio esta listo

```
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "estado": "ok",
  "modelo_activo": "simulado",
  "entorno": "desarrollo",
  "modelo": "sin clave"
}
```

#### E-10. El servicio pide un modelo que no esta disponible

Se obtiene arrancando el servicio con `MODELO=real` y sin `GEMINI_API_KEY`.

```
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
```

Respuesta: estado **503**.

```json
{
  "estado": "error",
  "modelo_activo": "ninguno",
  "motivo": "falta GEMINI_API_KEY",
  "entorno": "desarrollo",
  "modelo": "sin clave"
}
```

## POST /api/v1/chat

Consultar pruebas históricas y preparación de pruebas.

Responde consultas técnicas con citas verificables o guía de preparación (WIs).

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|-------|-------|-------------|
| `message` | 3 a 500 caracteres | Consulta técnica del ingeniero en lenguaje natural, entre 3 y 500 caracteres. |
| `session_id` | 1 a 64 caracteres, formato `^[a-zA-Z0-9_-]+$` | Identificador de sesión (1 a 64 caracteres alfanuméricos, guion o guion bajo). |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | Entrada invalida. |
| 503 | El modelo no esta disponible. |

**Ejemplos**

#### E-02. Una consulta tecnica que la muestra responde

```
curl -s -X POST http://127.0.0.1:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?", "session_id": "test-01"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/api/v1/chat', json={'message': 'Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?', 'session_id': 'test-01'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "response": "Según el registro de la prueba FT_044_CHL_E5.0-E5.1 (fuente: Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx), la tasa de penetración promedio registrada fue de 18,4 m/h a una presión de operación de 310 PSI con desgaste de pistón dentro de tolerancia.",
  "session_id": "test-01",
  "tool_calls_executed": [
    "rag_query_engine"
  ],
  "metrics": {
    "prompt_tokens": 20,
    "completion_tokens": 68,
    "total_tokens": 88,
    "latency_ms": 0.0,
    "estimated_cost_usd": 2.2e-05
  }
}
```

#### E-03. Una consulta legitima que la muestra no cubre

```
curl -s -X POST http://127.0.0.1:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Cual fue el desgaste de piston del martillo ficticio Z99 en Marte?", "session_id": "test-01"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/api/v1/chat', json={'message': 'Cual fue el desgaste de piston del martillo ficticio Z99 en Marte?', 'session_id': 'test-01'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "response": "El dato solicitado no se encuentra registrado en los informes ni planillas de la muestra local consultada.",
  "session_id": "test-01",
  "tool_calls_executed": [
    "rag_query_engine"
  ],
  "metrics": {
    "prompt_tokens": 24,
    "completion_tokens": 34,
    "total_tokens": 58,
    "latency_ms": 0.0,
    "estimated_cost_usd": 1.2e-05
  }
}
```

#### E-04. Falta el campo message

```
curl -s -X POST http://127.0.0.1:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "tasa de penetracion"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/api/v1/chat', json={'pregunta': 'tasa de penetracion'}); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "message",
      "problema": "Field required"
    }
  ]
}
```

#### E-11. Una consulta cuando el modelo no esta disponible

Se obtiene arrancando el servicio con `MODELO=real` y sin `GEMINI_API_KEY`.

```
curl -s -X POST http://127.0.0.1:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?", "session_id": "test-01"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/api/v1/chat', json={'message': 'Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?', 'session_id': 'test-01'}); print(r.status_code, r.json())"
```

Respuesta: estado **503**.

```json
{
  "codigo": "modelo_no_disponible",
  "mensaje": "El modelo pedido no esta disponible: falta GEMINI_API_KEY."
}
```

## GET /api/v1/pruebas/{test_id}

Consultar el detalle de una prueba catalogada.

Devuelve el registro de la prueba en la muestra local o 404 si no existe.

**Parametro de ruta**

| Nombre | Regla | Descripcion |
|--------|-------|-------------|
| `test_id` | formato `^FT_\d{3}_[A-Z]{3}_[A-Za-z0-9._-]+$` | Identificador con formato FT_000_ISO3_MODELO. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 404 | El recurso no existe. |
| 422 | Entrada invalida. |

**Pruebas catalogadas (muestra local)**

| Prueba | Archivo fuente |
|--------|----------------|
| `FT_044_CHL_E5.0-E5.1` | `Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx` |
| `FT_051_USA_P4SHQ` | `Informe_Visita_V01_FT_051_USA_P4SHQ.docx` |

Cualquier otra prueba con formato valido da 404.

**Ejemplos**

#### E-05. Una prueba catalogada que existe

```
curl -s http://127.0.0.1:8000/api/v1/pruebas/FT_044_CHL_E5.0-E5.1
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/api/v1/pruebas/FT_044_CHL_E5.0-E5.1'); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "test_id": "FT_044_CHL_E5.0-E5.1",
  "archivo": "Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx",
  "resumen": "Según el registro de la prueba FT_044_CHL_E5.0-E5.1 (fuente: Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx), la tasa de penetración promedio registrada fue de 18,4 m/h a una presión de operación de 310 PSI con desgaste de pistón dentro de tolerancia."
}
```

#### E-06. Una prueba con formato valido que no existe

```
curl -s http://127.0.0.1:8000/api/v1/pruebas/FT_999_CHL_Z99
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/api/v1/pruebas/FT_999_CHL_Z99'); print(r.status_code, r.json())"
```

Respuesta: estado **404**.

```json
{
  "codigo": "no_encontrado",
  "mensaje": "No existe la prueba FT_999_CHL_Z99."
}
```

#### E-07. Un identificador de prueba mal formado

```
curl -s http://127.0.0.1:8000/api/v1/pruebas/044
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/api/v1/pruebas/044'); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "test_id",
      "problema": "String should match pattern '^FT_\\d{3}_[A-Z]{3}_[A-Za-z0-9._-]+$'"
    }
  ]
}
```

## POST /api/v1/reports/generate

Generar informe técnico Word (.docx).

Genera un informe técnico .docx con los datos consolidados de la prueba.

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|-------|-------|-------------|
| `test_id` | formato `^FT_\d{3}_[A-Z]{3}_[A-Za-z0-9._-]+$` | Código identificador de la prueba con formato FT_000_ISO3_MODELO. |
| `product_model` | 2 a 50 caracteres | Modelo del martillo o componente evaluado (2 a 50 caracteres). |
| `country_iso3` | formato `^[A-Z]{3}$` | Código ISO3 del país de la faena (3 letras mayúsculas). |
| `rop_avg_mh` | > 0.0 y <= 200.0 | Tasa de penetración promedio registrada en m/h (mayor a 0 y hasta 200). |
| `operating_pressure_psi` | > 0.0 y <= 1000.0 | Presión de operación promedio en PSI (mayor a 0 y hasta 1000). |
| `conclusions` | 10 a 2000 caracteres | Resumen técnico y conclusiones de cierre (10 a 2000 caracteres). |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | Entrada invalida. |

**Ejemplos**

#### E-08. Generacion de informe tecnico Word

```
curl -s -X POST http://127.0.0.1:8000/api/v1/reports/generate \
  -H "Content-Type: application/json" \
  -d '{"test_id": "FT_044_CHL_E5.0-E5.1", "product_model": "E5.0-E5.1", "country_iso3": "CHL", "rop_avg_mh": 18.4, "operating_pressure_psi": 310.0, "conclusions": "Desgaste uniforme dentro de tolerancia tras 1.200 m perforados."}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/api/v1/reports/generate', json={'test_id': 'FT_044_CHL_E5.0-E5.1', 'product_model': 'E5.0-E5.1', 'country_iso3': 'CHL', 'rop_avg_mh': 18.4, 'operating_pressure_psi': 310.0, 'conclusions': 'Desgaste uniforme dentro de tolerancia tras 1.200 m perforados.'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "message": "Informe técnico Word generado exitosamente.",
  "filename": "Informe_Tecnico_FT_044_CHL_E5.0-E5.1.docx",
  "download_url": "/api/v1/reports/download/Informe_Tecnico_FT_044_CHL_E5.0-E5.1.docx"
}
```

#### E-09. Informe con tasa de penetracion fuera de rango

```
curl -s -X POST http://127.0.0.1:8000/api/v1/reports/generate \
  -H "Content-Type: application/json" \
  -d '{"test_id": "FT_044_CHL_E5.0-E5.1", "product_model": "E5.0-E5.1", "country_iso3": "CHL", "rop_avg_mh": -5, "operating_pressure_psi": 310.0, "conclusions": "Desgaste uniforme dentro de tolerancia tras 1.200 m perforados."}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/api/v1/reports/generate', json={'test_id': 'FT_044_CHL_E5.0-E5.1', 'product_model': 'E5.0-E5.1', 'country_iso3': 'CHL', 'rop_avg_mh': -5, 'operating_pressure_psi': 310.0, 'conclusions': 'Desgaste uniforme dentro de tolerancia tras 1.200 m perforados.'}); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "rop_avg_mh",
      "problema": "Input should be greater than 0"
    }
  ]
}
```

## Formato de los errores

Todos los errores tienen la misma forma:

| Campo | Descripcion |
|-------|-------------|
| `codigo` | Código estable del error. |
| `mensaje` | Explicación legible del error. |
| `campos` | Detalle por campo, si aplica. |
