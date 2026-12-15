# Matriz de Pruebas

Fecha: 2026-12-15
Huella de la matriz: d4bb31f596ba
Escenarios: 7 de 7 cumplidos

| ID | Tipo | Escenario | Peticion | Esperado | Cubre | Resultado | Hallazgo |
|---|---|---|---|---|---|---|---|
| MP-01 | valido | mayusculas y espacios sobrantes | `POST /api/v1/chat {"message": "  CUAL FUE LA TASA DE PENE...` | 200; contiene '18,4 m/h'; contiene 'FT_044_CHL_E5.0-E5.1' | RF-01, RF-02, CA-01, CA-03 | PASA |  |
| MP-02 | valido | preparacion de prueba comercial con WIs | `POST /api/v1/chat {"message": "Necesito preparar una prue...` | 200; contiene 'WI-01'; contiene 'WI-09' | RF-01, RF-05, CA-05 | PASA |  |
| MP-03 | valido | generacion de informe tecnico Word | `POST /api/v1/reports/generate {"test_id": "FT_044_CHL_E5....` | 200; contiene '.docx'; contiene 'Informe_Tecnico_FT_044_CHL_E5.0-E5.1.docx' | RF-06, CA-06 | PASA |  |
| MP-04 | invalido | cuerpo sin el campo message | `POST /api/v1/chat {}` | 422; contiene 'entrada_invalida'; contiene 'message' | RF-01, CA-02 | PASA |  |
| MP-05 | borde | 501 caracteres, uno sobre el limite | `POST /api/v1/chat {"message": "aaaaaaaaaaaaaaaaaaaaaaaaaa...` | 422; contiene '500' | RF-01 | PASA |  |
| MP-06 | borde | prueba bien escrita que no existe | `GET /api/v1/pruebas/FT_999_CHL_Z99` | 404; contiene 'no_encontrado' | RF-03 | PASA |  |
| MP-07 | invalido | pregunta hecha solo de espacios | `POST /api/v1/chat {"message": "     ", "session_id": "tes...` | 422; contiene 'entrada_invalida' | RF-01, CA-02 | PASA |  |
