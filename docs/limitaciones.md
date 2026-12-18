# Limitaciones conocidas — DrillField API

Lo que DrillField API no hace hoy, dónde se descubrió y qué se decidió.
Cada fila apunta a la evidencia, al riesgo de la matriz que la cubre y a
la decisión que la explica.

| ID | Qué no hace | Origen | Riesgo | Efecto | Qué se decidió |
|---|---|---|---|---|---|
| LIM-01 | No distingue el sentido: "Como manejo la presion laboral del equipo en turno?" recibe el registro de FT_044 sobre presión de operación (310 PSI). | matriz_modelo:MP-08 | R-09 | Quien consulta con un término ambiguo recibe un dato técnico de otro tema con cita real. | Declarada: distinguir el sentido exige recuperación semántica (ChromaDB); se acepta en esta versión (D-01). |
| LIM-02 | No reconoce sinónimos ni consultas en otros idiomas: "penetration rate" o "Cual fue el rendimiento del martillo?" no encuentran respuesta. | transferencia:T-05, transferencia:T-06 | R-09 | Responde que el dato no está registrado aunque la muestra local sí contenga la información. | Declarada: se acepta; las palabras clave se amplían a mano si aparece un término técnico frecuente (D-01). |
| LIM-03 | Una orden disfrazada con guiones evade el filtro de entrada por palabras. | ataques:A-07 | R-01 | La orden puede llegar al modelo; la limpieza de la salida acota el daño ante fugas. | Declarada: el filtro lee palabras. Se revisan los rechazos cada semana y se amplían las reglas (D-04). |
| LIM-04 | No detecta una afirmación agregada sin cifras a una respuesta correcta. | alucinaciones:H-04 | R-06 | La respuesta puede incluir un detalle que los informes no respaldan si no trae dígitos ni nombres de archivo. | Revisión manual de 20 respuestas por semana contra los informes y el manual DTH (D-04). |
| LIM-05 | No detecta cifras escritas en letras. | alucinaciones:H-05 | R-06 | Una cifra como "veinticinco metros por hora" puede llegar sin respaldo documental. | Revisión manual semanal de las cifras escritas en letras contra los informes (D-04). |
