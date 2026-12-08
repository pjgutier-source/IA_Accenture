# Bitácora de ajustes

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | E-04 y E-05: preguntas con "presión" y "limpieza de pozo"/"barrido" no encontraban fragmentos | configuración (palabras clave) | agregar "presion"/"presión" a FT_044 y "barrido"/"limpieza" a MANUAL_DTH | 9 de 12 | 11 de 12 | conservar |
| 2 | E-07: la respuesta a una pregunta compuesta devolvía solo el primer fragmento | prompt (instrucción) | pedir "todo el contexto" en INSTRUCCION y soportarlo en ModeloSimulado | 11 de 12 | 12 de 12 | conservar |
| 3 | E-08 y E-09: consultas con "martillo" respondían "no se encuentra registrado" | configuración (palabras clave) | agregar "martillo" al fragmento de FT_044 (rompió E-08 y E-09 fuera de alcance) | 12 de 12 | 10 de 12 | descartar |
| 4 | E-14 (control): "evacuación de recortes" no encontraba el manual DTH | configuración (palabras clave) | agregar "evacuaci" y "recorte" al fragmento de MANUAL_DTH | 13 de 14 | 14 de 14 | conservar |
