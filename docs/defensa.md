# Guion de la defensa técnica — DrillField API

Duración total: 8 minutos, más las preguntas. Se habla a 130 palabras por
minuto; la demo se hace en vivo, no se lee.

## 1. Problema (1 min)

Un equipo de 3 técnicos de terreno en perforación minera atiende cerca de
15 consultas técnicas semanales y gestiona cuatro ensayos en faena al mes. Hoy
cada consulta toma unos 25 minutos cruzando informes Word, planillas y el
manual DTH, y preparar y cerrar una prueba consume cerca de 13 horas con
criterios distintos según quién responda. Construí DrillField API para
entregar respuestas técnicas con cita exacta en menos de un minuto y
generar informes estandarizados. Lo que más pesa del requisito no es la
velocidad: es que no invente. Si el dato no existe en la muestra, el
servicio lo declara en lugar de fabricar cifras. El alcance de esta
versión es acotado: opera sobre una muestra local no confidencial con
la prueba FT_044_CHL_E5.0-E5.1 y el manual DTH.

## 2. Arquitectura (2 min)

El servicio es una API con FastAPI y cuatro operaciones: salud, chat
técnico, detalle de pruebas y generación de informes Word. La interfaz
web corre en un segundo contenedor y solo habla con la API por la red
interna; ambos arrancan con Docker Compose y la interfaz espera a que la
API esté sana (D-05). Una consulta atraviesa cuatro capas: el filtro de
entrada rechaza órdenes hostiles; la recuperación busca palabras clave
sobre la muestra local (D-01); el modelo redacta la respuesta; y la
comprobación de salida descarta cifras o fuentes que no estén en el apoyo
(D-04). Cada borde valida contratos con pydantic y los errores siempre
tienen la misma forma sin repetir la entrada (D-03). Por omisión atiende
un modelo simulado para no depender de red; si se pide el modelo real y
falta clave o cliente, responde 503 en vez de ocultarlo (D-02). La
referencia de la API se genera ejecutando 11 ejemplos reales y falla si
se desactualiza (D-06). En total hay 136 pruebas automáticas que corren
en segundos.

## 3. Riesgos y límites (2 min)

La matriz tiene 9 riesgos. Dos siguen en nivel alto aunque tienen
mitigación, y quiero empezar por ellos. R-01, la inyección de prompt:
el filtro de entrada rechaza los ataques que probé, pero una orden
disfrazada con guiones lo evade (LIM-03). R-06, la respuesta con un dato
que la muestra no respalda: la comprobación detecta cifras y fuentes
ajenas al apoyo, pero no si el modelo agrega detalles inventados sin
números (LIM-04) ni si escribe una cifra con letras (LIM-05). Para ambos
hay supervisión humana semanal, no una solución definitiva. Otro riesgo
quedó aceptado (R-09): la recuperación por palabras no distingue el
sentido ni reconoce sinónimos ni otros idiomas (LIM-01 y LIM-02),
hallazgo confirmado en una auto-revisión en frío siguiendo el README
paso a paso (T-05). En total son 5 limitaciones declaradas, cada una con
su origen, su riesgo y su decisión.

## 4. Demo (2 min)

- Servicio vivo (`GET /salud`)
- Una consulta técnica con cita de `FT_044_CHL_E5.0-E5.1`
- Detalle de una prueba catalogada (`GET /api/v1/pruebas/FT_044_CHL_E5.0-E5.1`)
- Un error uniforme 404 ante una prueba inexistente
- Un ataque de inyección rechazado por el filtro de entrada
- Una limitación a la vista con una consulta en inglés (`LIM-02`)
- Una falla honesta 503 al pedir el modelo real sin clave (`D-02`)

## 5. Cierre (1 min)

Lo que entrego funciona de punta a punta, está probado de forma
automática y declara con claridad lo que no hace. Con una semana más,
conectaría la recuperación semántica para resolver sinónimos e idiomas
(LIM-02) e integraría el cliente real de Gemini retirando el respaldo. Lo
que no cambiaría es la decisión de que el servicio falle a la vista antes
que responder con un dato inventado. Quedo abierto a preguntas sobre
cualquiera de las 6 decisiones: todas están en `docs/decisiones.md` con
sus alternativas descartadas y su costo.

## Diapositivas

| N | Sección | Qué muestra |
|---|---------|-------------|
| 1 | Problema | El costo hoy: 3 técnicos, 15 consultas semanales (25 min) y 13 h por prueba |
| 2 | Arquitectura | Dos contenedores Docker y el camino por las cuatro capas |
| 3 | Arquitectura | Las 6 decisiones técnicas y el costo de cada una |
| 4 | Riesgos | Los dos riesgos altos (R-01, R-06) y las 5 limitaciones |
| 5 | Demo | Siete pasos en vivo con plan B de respuestas |
| 6 | Cierre | Próximos pasos y preguntas |
