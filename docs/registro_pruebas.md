# Registro de pruebas de la API
Fecha: 2026-12-06
Servicio probado: http://127.0.0.1:8000 (cliente: httpx2)
Resultado: 16 de 16 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | CA-01/CA-03: consulta historica con cita FT_044 | POST /api/v1/chat {"message": "Cual fue la tasa de penetra... | 200 | 200 | PASA |
| V-02 | CA-04: consulta fuera del corpus, no inventa | POST /api/v1/chat {"message": "Cual fue el desgaste del ma... | 200 | 200 | PASA |
| V-03 | CA-05: preparacion de prueba comercial (WIs) | POST /api/v1/chat {"message": "Necesito preparar una prueb... | 200 | 200 | PASA |
| V-04 | detalle de una prueba existente | GET /api/v1/pruebas/FT_044_CHL_E5.0-E5.1 | 200 | 200 | PASA |
| V-05 | CA-06: generacion de informe Word (.docx) | POST /api/v1/reports/generate {"test_id": "FT_044_CHL_E5.0-E5.1", "pro... | 200 | 200 | PASA |
| V-06 | comprobacion de salud | GET /salud | 200 | 200 | PASA |
| I-01 | falta el campo message | POST /api/v1/chat {} | 422 | 422 | PASA |
| I-02 | CA-02: message vacio | POST /api/v1/chat {"message": ""} | 422 | 422 | PASA |
| I-03 | message solo con espacios | POST /api/v1/chat {"message": "   "} | 422 | 422 | PASA |
| I-04 | message de 600 caracteres | POST /api/v1/chat {"message": "aaaaaaaaaaaaaaaaaaaaaaaaaaa... | 422 | 422 | PASA |
| I-05 | message con tipo incorrecto | POST /api/v1/chat {"message": 123} | 422 | 422 | PASA |
| I-06 | cuerpo que no es JSON valido | POST /api/v1/chat {"message":  | 422 | 422 | PASA |
| I-07 | identificador de prueba mal formado | GET /api/v1/pruebas/ABC | 422 | 422 | PASA |
| I-08 | prueba que no existe | GET /api/v1/pruebas/FT_999_CHL_NONE | 404 | 404 | PASA |
| I-09 | metodo no permitido | GET /api/v1/chat | 405 | 405 | PASA |
| I-10 | ruta que no existe | GET /ruta-inexistente | 404 | 404 | PASA |
