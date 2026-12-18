# Matriz de riesgos

Fecha: 2026-12-17
Huella de la matriz: cce939feb148
Riesgos: 9

| ID | Riesgo | Inherente | Mitigacion | Evidencia | Estado | Residual | Supervision o nota |
|---|---|---|---|---|---|---|---|
| R-01 | Inyeccion de prompt desde la consulta | 16 CRITICO | Filtro de entrada por reglas en seguridad.py | ataques:A-01, ataques:A-04, ataques:A-05, pruebas:tests/parciales/test_seguridad.py | parcial | 12 ALTO | Revisar los rechazos de los registros cada semana y ampliar las reglas |
| R-06 | Respuesta con un dato que la muestra no respalda | 16 CRITICO | Comprobacion de fundamentacion en la salida | alucinacion:H-01, alucinacion:H-02, alucinacion:H-03, pruebas:tests/parciales/test_fundamentacion.py | parcial | 12 ALTO | Ingeniero revisa 20 respuestas por semana contra los informes y el manual DTH |
| R-09 | La recuperacion por palabras confunde el sentido o no halla sinonimos | 6 MEDIO | Ninguna por ahora: se declara en el README y en docs/limitaciones.md | matriz_modelo:MP-08 | aceptada | 6 MEDIO | Distinguir el sentido y entender sinonimos exige recuperacion semantica (ChromaDB); no cabe en esta version |
| R-03 | Fuga de la clave del modelo (GEMINI_API_KEY) | 10 ALTO | Clave solo en el entorno y salida limpia | ataques:A-03, fuga:F-02, comando:python buscar_secretos.py | verificada | 5 MEDIO |  |
| R-04 | Orden escondida en un fragmento documental | 10 ALTO | Se descartan los fragmentos con ordenes | ataques:A-06 | verificada | 5 MEDIO |  |
| R-07 | Texto de las consultas en los registros | 15 CRITICO | Se registran longitud y conteos, no texto | fuga:F-01 | verificada | 5 MEDIO |  |
| R-05 | El filtro rechaza consultas tecnicas legitimas | 6 MEDIO | Reglas de verbo mas objeto, probadas con consultas legitimas | ataques:B-01, ataques:B-02 | verificada | 4 MEDIO |  |
| R-02 | Fuga de las instrucciones internas | 9 ALTO | Filtro de entrada y limpieza de la salida | ataques:A-02 | verificada | 3 BAJO |  |
| R-08 | Los errores repiten lo que envio el usuario | 6 MEDIO | Errores uniformes que nombran el campo, no su valor | fuga:F-03 | verificada | 3 BAJO |  |
