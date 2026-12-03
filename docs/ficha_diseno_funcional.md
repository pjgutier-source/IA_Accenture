# Ficha de Diseño Funcional

## 1. Problema de negocio

El equipo de ingeniería de terreno (10 integrantes aproximadamente) de una empresa fabricante de herramientas de perforación minera (martillos DTH y bits) atiende cerca de 20 consultas técnicas semanales y gestiona unas 4 pruebas en faena al mes (estimación). Hoy, para validar parámetros operativos, revisar antecedentes de desgaste o preparar y cerrar una prueba, cada ingeniero debe cruzar a mano múltiples fuentes dispersas —informes Word y planillas Excel de pruebas históricas, el catálogo de pruebas, un manual técnico de operación y mantenimiento y 9 instrucciones de trabajo—, además de consolidar tablas y redactar informes desde cero.

Cada consulta técnica toma cerca de 25 minutos (estimación), preparar el protocolo y redactar el informe de cierre consume alrededor de 13 horas por prueba (estimación: 5 horas en preparación y 8 horas en consolidación y cierre), y tanto las recomendaciones como los reportes varían en criterio y formato según quién los elabore. Se espera que cualquier integrante del equipo obtenga respuestas técnicas verificables con cita exacta de su fuente en menos de 1 minuto —sin valores inventados cuando el dato no exista— y reduzca a menos de 2,5 horas el tiempo de preparación y estructuración de informes de cierre bajo un estándar común, operando sobre una muestra acotada, local y no confidencial de documentos y registros técnicos (anonimizados cuando corresponda), sin requerir acceso a sistemas internos.

## 2. Requerimientos y alcance (MVP)
### Requerimientos funcionales
- RF-01: El usuario envía una consulta técnica de texto y un `session_id` a `POST /api/v1/chat` y recibe una respuesta en JSON con el texto generado, las herramientas ejecutadas y las métricas de uso.
- RF-02: Cada respuesta generada sobre el corpus documental incluye al menos una cita explícita con el identificador de prueba (`FT_...`) o el nombre del archivo fuente.
- RF-03: Cuando una consulta solicita una métrica o prueba inexistente en los documentos indexados, `POST /api/v1/chat` declara explícitamente que el dato no está registrado sin inventar valores numéricos.
- RF-04: El usuario envía una consulta y filtros opcionales (`test_id`, `country_iso3`, `product_model`) a `POST /api/v1/rag/query` y recibe en JSON los fragmentos recuperados con su puntaje de similitud y metadatos de origen.
- RF-05: El usuario solicita orientación para preparar una prueba (de desarrollo de producto o comercial) en `POST /api/v1/chat` y recibe las instrucciones de trabajo aplicables (WI-01 a WI-09) junto con parámetros base de referencia.
- RF-06: El usuario envía los datos estructurados de una prueba a `POST /api/v1/reports/generate` y recibe en JSON el nombre del archivo Word (`.docx`) generado y su ruta de descarga.
- RF-07: El usuario solicita `GET /api/v1/reports/download/{filename}` y descarga el archivo `.docx` correspondiente, o recibe HTTP `404` si el archivo no existe.
- RF-08: El usuario consulta `GET /api/v1/health` y recibe un JSON con el estado general del servicio, la conectividad al proveedor del modelo, el estado de la base documental y la cantidad de pruebas catalogadas.
- RF-09: El usuario envía un `session_id` a `POST /api/v1/chat/reset` y recibe confirmación JSON de que el historial conversacional de esa sesión fue reiniciado.
- RF-10: El usuario consulta pruebas y descarga informes a través de una interfaz web gráfica corporativa.
- RF-11: El servicio sincroniza automáticamente documentos desde carpetas de red corporativas en vivo o sistemas ERP/CRM.

### Requerimientos no funcionales
- RNF-01: (Rendimiento — latencia) `POST /api/v1/chat` responde en menos de 8 segundos y `POST /api/v1/rag/query` en menos de 3 segundos en al menos 9 de cada 10 consultas de prueba.
- RNF-02: (Rendimiento — costo) Cada consulta a `POST /api/v1/chat` registra tokens y costo estimado en USD, manteniéndose por debajo de 0,01 USD por consulta en el 100% de 10 consultas de prueba.
- RNF-03: (Seguridad y privacidad) En los registros de 10 consultas de prueba, 0 líneas exponen claves de API (`GEMINI_API_KEY`) ni el contenido completo de los documentos recuperados, y se bloquean el 100% de 5 casos de prueba de inyección de prompts e intentos de *path traversal* en descargas.
- RNF-04: (Operación) El servicio levanta desde cero en contenedor siguiendo el `README.md` en menos de 10 minutos y responde HTTP `200` con estado `"ok"` en `GET /api/v1/health`.
- RNF-05: (Calidad de la respuesta) En un conjunto de 10 consultas técnicas de prueba (incluyendo al menos 2 sobre datos inexistentes), al menos 8 de 10 respuestas citan la fuente correcta y el 100% de las consultas sin respaldo en el corpus declaran la ausencia del dato sin inventar cifras.

### Alcance
Imprescindible: RF-01, RF-02, RF-03, RF-05, RF-06
Deseable: RF-04, RF-07, RF-08, RF-09
Fuera de alcance: RF-10 (el programa no incluye frontend y el foco es Backend / Integración de APIs), RF-11 (exige acceso a sistemas y datos reales de la empresa)

## 3. Arquitectura de la solución

Diagrama: docs/diagrama_arquitectura.png

- Modelo: Gemini mediante API (`gemini-3.5-flash-lite` y `gemini-embedding-001`), con la clave `GEMINI_API_KEY` en el archivo `.env`.
- Vector store: ChromaDB persistido en la carpeta `data/chroma_db/`, con metadatos de prueba (`FT_...`), país y modelo de producto.
- Orquestación: Agente orquestador, que coordina el filtro de seguridad contra inyección de prompts, la recuperación documental con citas, la preparación de pruebas (WIs) y la generación de informes `.docx`.
- Exposición: Servicio FastAPI con endpoints REST documentados en OpenAPI/Swagger (`/api/v1/chat`, `/api/v1/rag/query`, `/api/v1/reports/generate`, `/api/v1/reports/download` y `/api/v1/health`).
- Empaquetado: Contenedor Docker (`Dockerfile` y `docker-compose.yml`) con el índice de ChromaDB y los informes generados montados como volúmenes persistentes.

## 4. Criterios de aceptación
[PENDIENTE: se completa en el Bloque 34]

## 5. Plan de construcción por hitos
[PENDIENTE: se completa en el Bloque 34]