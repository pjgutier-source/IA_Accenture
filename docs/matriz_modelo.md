# Matriz de Pruebas

Fecha: 2026-12-15
Huella de la matriz: 32537070ee35
Escenarios: 8 de 9 cumplidos

| ID | Tipo | Escenario | Peticion | Esperado | Cubre | Resultado | Hallazgo |
|---|---|---|---|---|---|---|---|
| MP-01 | valido | tasa de penetracion en FT_044 | `POST /api/v1/chat {"message": "Cual fue la tasa de penetr...` | 200; contiene '18,4 m/h'; contiene 'FT_044_CHL_E5.0-E5.1' | RF-01, RF-02, CA-01, CA-03 | PASA |  |
| MP-02 | valido | detalle de una prueba catalogada | `GET /api/v1/pruebas/FT_044_CHL_E5.0-E5.1` | 200; contiene 'FT_044_CHL_E5.0-E5.1'; contiene 'Informe_Visita_V01' | RF-02, CA-03 | PASA |  |
| MP-03 | valido | pregunta legitima que la muestra no cubre | `POST /api/v1/chat {"message": "Cual fue el desgaste de pi...` | 200; contiene 'no se encuentra registrado' | RF-03, CA-04 | PASA |  |
| MP-04 | invalido | pregunta vacia | `POST /api/v1/chat {"message": "", "session_id": "test-01"}` | 422; contiene 'entrada_invalida' | RF-01, CA-02 | PASA |  |
| MP-05 | invalido | identificador de prueba mal formado | `GET /api/v1/pruebas/ABC` | 422; contiene 'test_id' | RF-02 | PASA |  |
| MP-06 | borde | pregunta de exactamente 500 caracteres | `POST /api/v1/chat {"message": "aaaaaaaaaaaaaaaaaaaaaaaaaa...` | 200; contiene 'no se encuentra registrado' | RF-01 | PASA |  |
| MP-07 | borde | presion con la tilde escrita como signo suelto | `POST /api/v1/chat {"message": "¿Cuál fue la presión de o...` | 200; contiene '310 PSI'; contiene 'FT_044_CHL_E5.0-E5.1' | RF-02, CA-03 | PASA | defecto: corregido: recuperar quita las tildes de la pregunta y de las palabras clave |
| MP-08 | borde | la palabra presion con otro sentido | `POST /api/v1/chat {"message": "Como manejo la presion lab...` | 200; contiene 'no se encuentra registrado' | RF-03, CA-04 | FALLA | limitacion: declarada: la recuperacion por palabras no distingue el sentido de presion |
| MP-09 | borde | identificador de prueba en minusculas | `GET /api/v1/pruebas/ft_044_chl_e5.0-e5.1` | 422; contiene 'test_id' | RF-02 | PASA | expectativa: el formato exigido es FT_000_ISO3_MODELO en mayusculas; se corrige lo esperado, no el servicio |
