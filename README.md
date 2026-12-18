# DrillField API

Servicio REST de asistencia técnica en perforación minera que responde
consultas sobre pruebas en terreno con citas verificables, orienta la
preparación de pruebas (WI-01 a WI-09), genera informes técnicos Word
(`.docx`) y expone una interfaz web mínima para probarlo. Opera sobre
una muestra local no confidencial.

Tiene cuatro operaciones principales, todas documentadas en
http://127.0.0.1:8000/docs cuando el servicio está arriba:

- `GET /salud`: indica si el servicio está listo y qué modelo atiende.
- `POST /api/v1/chat`: recibe `{"message": "...", "session_id": "..."}`
  y devuelve la respuesta fundamentada, herramientas ejecutadas y métricas.
- `GET /api/v1/pruebas/{test_id}`: devuelve el detalle de una prueba
  catalogada con el formato `FT_000_ISO3_MODELO` (en la muestra local
  existen `FT_044_CHL_E5.0-E5.1` y `FT_051_USA_P4SHQ`; ver ejemplos y
  detalle en `docs/api.md`).
- `POST /api/v1/reports/generate`: genera un informe técnico Word
  (`.docx`) con los datos estructurados de una prueba.

En Windows PowerShell, usa `curl.exe` o los ejemplos en Python de
`docs/api.md` para enviar peticiones JSON.

## Requisitos

- Docker con Compose. Comprueba con `docker compose version`.
- Los puertos 8000 y 8080 libres en tu equipo.
- Opcional, para probar o desarrollar sin Docker: Python 3.12 o superior
  (la misma versión que usa la imagen) y las librerías de
  `requirements-dev.txt`.

## Instalación para desarrollo

Solo hace falta para ejecutar las pruebas o arrancar la API sin Docker.
Desde la raíz del repositorio:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

En Windows PowerShell, la activación es `.venv\Scripts\activate`.

## Configuración

1. Copia el archivo de ejemplo: `cp .env.example .env` (en Windows
   PowerShell: `Copy-Item .env.example .env`).
2. Completa los valores en `.env`. El archivo `.env` no se sube a git.

- `GEMINI_API_KEY` (secreto): clave de la API de Gemini. Puede quedar
  vacía: el servicio arranca igual con el modelo simulado y `/salud`
  informa `"sin clave"`.
- `ENTORNO` (configuración): `desarrollo` o `produccion`. Por omisión,
  `desarrollo`.
- `MODELO` (configuración): `simulado` (por omisión) o `real`. Con
  `real` el servicio exige el cliente real de Gemini.
- `PERMITIR_RESPALDO` (configuración): `1` permite que `ModeloRespaldo`
  reemplace al modelo real si no está disponible. Por omisión, `0`: el
  servicio falla a la vista con HTTP 503. Ver `docs/respaldos.md`.
- `RECUPERACION` (configuración): `local` (por omisión, lee
  `corpus_muestra/` en disco sin red) o `vectorstore` (consulta el índice
  ChromaDB generado con `python ingestar_corpus.py` tras instalar
  `requirements-rag.txt`).

## Cómo arrancar

Con Docker Compose (API e interfaz web):

```bash
docker compose up -d --build
```

Cuando termine, la solución queda disponible en estas direcciones:

- API y documentación OpenAPI (Swagger): http://127.0.0.1:8000/docs
- Interfaz web: http://127.0.0.1:8080

Para arrancar solo la API sin Docker (con el entorno virtual activo):

```bash
python -m uvicorn servicio.main:app --port 8000
```

## Cómo comprobar que funciona

1. `docker compose ps` debe mostrar `api` e `interfaz` en estado `healthy`.
2. Abre http://127.0.0.1:8080, escribe
   `Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?`
   y pulsa **Preguntar**: debe aparecer una respuesta JSON citando
   `FT_044_CHL_E5.0-E5.1`.
3. Desde la terminal, consulta http://127.0.0.1:8000/salud: debe devolver
   `"estado":"ok"`. Con `MODELO=simulado`, `"modelo_activo"` es
   `"simulado"` y `"modelo":"sin clave"` no indica un error.
4. Opcional, con el entorno virtual activo:
   - `python verificar_dockerfile.py` y `python verificar_dockerfile.py interfaz/Dockerfile`
     terminan con "7 de 7 reglas cumplidas".
   - `python buscar_secretos.py` comprueba que no haya secretos expuestos.
   - `python verificar_stack.py` y `python verificar_entrega.py` terminan
     con "7 de 7 comprobaciones cumplidas".

## Pruebas

Con el entorno virtual activo y desde la raíz del repositorio:

```bash
python -m pytest -q
```

Ejecuta las pruebas parciales de componentes (`tests/parciales/`) y las
pruebas HTTP del contrato (`tests/test_api.py`). Adicionalmente, se
pueden ejecutar los verificadores de calidad, seguridad y defensa:

- `python verificar_matriz.py`, `python verificar_mitigaciones.py` y
  `python verificar_riesgos.py` (calidad, seguridad y riesgos).
- `python medir_guion.py` (valida `docs/defensa.md` contra el proyecto).
- `python ensayo_demo.py` y `python ensayo_demo.py --comprobar` (ensaya
  la demo en vivo y comprueba `docs/demo_respaldo.md`).
- `python verificar_gate3.py` (o con `--con-docker --escribir` para
  generar `docs/gate3.md` con las comprobaciones en contenedor).

## Decisiones técnicas

El detalle de cada una, con las alternativas descartadas y lo que
cuesta, está en `docs/decisiones.md`.

- **Recuperación por palabras clave sobre muestra local, sin embeddings (D-01).**
  La muestra técnica es acotada y se busca una ejecución repetible sin red
  ni claves. El costo está en las limitaciones: no distingue el sentido de
  una palabra ni reconoce sinónimos.
- **Modelo simulado por omisión y respaldo explícito (D-02).** Las pruebas no
  dependen de una API externa. El modelo real se solicita con `MODELO=real`
  y, si no está disponible, responde HTTP 503 en lugar de ocultar el fallo;
  el respaldo solo se activa con `PERMITIR_RESPALDO=1` (`docs/respaldos.md`).
- **Contratos estrictos y errores uniformes (D-03).** Todas las entradas se
  validan con Pydantic en `servicio/esquemas.py` y los errores siguen el
  mismo formato JSON en `servicio/errores.py`, sin repetir la entrada.
- **Defensa en capas contra inyección, fugas y alucinaciones (D-04).** Un filtro
  revisa la entrada y los fragmentos recuperados, la salida oculta secretos
  e instrucciones internas, y `servicio/fundamentacion.py` bloquea cifras o
  fuentes inventadas; los registros guardan solo longitud y conteos.
- **Dos contenedores desacoplados (D-05).** La interfaz web en `interfaz/` solo
  se comunica con la API por la red interna de Compose y no accede a la
  clave ni a la lógica del modelo.
- **Documentación generada y comprobable (D-06).** `docs/api.md` se genera
  ejecutando ejemplos reales contra el servicio y `python generar_api_md.py --comprobar`
  avisa si quedó desactualizado.

## Limitaciones conocidas

Cada una está en `docs/limitaciones.md`, con su origen, su efecto y lo
que se decidió.

- **LIM-01. No distingue el sentido.** Una pregunta como "Como manejo la
  presion laboral del equipo en turno?" contiene "presion" y recibe el
  registro de `FT_044_CHL_E5.0-E5.1` (310 PSI) (escenario `MP-08` de
  `docs/matriz_modelo.md`).
- **LIM-02. No reconoce sinónimos ni otros idiomas.** Consultas como
  "penetration rate" o "Cual fue el rendimiento del martillo?" responden
  que el dato no está registrado.
- **LIM-03. Una orden disfrazada con guiones evade el filtro de entrada**
  (`A-07`, documentado en `docs/matriz_riesgos.md`).
- **LIM-04. No detecta una afirmación agregada** sin cifras a una
  respuesta correcta (`H-04`, `docs/registro_alucinaciones.md`).
- **LIM-05. No detecta cifras escritas en letras** (`H-05`,
  `docs/registro_alucinaciones.md`).

## Estructura del repositorio

- `servicio/`: la API FastAPI (rutas, esquemas, lógica, cadena modular,
  respaldo, fundamentación, seguridad y errores uniformes).
- `interfaz/`: la página web mínima y su contenedor.
- `tests/`: pruebas parciales de componentes y pruebas HTTP de la API.
- `docs/`: ficha de diseño funcional, matrices de pruebas y riesgos,
  bitácora de ajustes, respaldos, decisiones, limitaciones, guion de
  defensa e informe del Gate (`docs/gate3.md`).
- `medir_guion.py`, `ensayo_demo.py`, `rubrica_gate3.py` y
  `verificar_gate3.py`: ensayo de la demo, rúbrica y verificador del Gate 3.
- `corpus_muestra/`: 5 documentos técnicos de muestra anonimizados
  (manual DTH, procedimiento, WIs e informes `FT_044` y `FT_051`).
- `ingestar_corpus.py` y `requirements-rag.txt`: ingesta opcional de
  `corpus_muestra/` en ChromaDB (`RECUPERACION=vectorstore`).
- `compose.yaml` y `Dockerfile`: definición de imágenes y composición.
- `requirements.txt` y `requirements-dev.txt`: dependencias de ejecución
  y de desarrollo/pruebas.

## Cómo detener

```bash
docker compose down
```

## Problemas frecuentes

- **`Bind for 0.0.0.0:8000 failed: port is already allocated.` o
  `address already in use`.** Otro programa o contenedor usa el puerto
  8000 (o 8080). Detén ese proceso o cambia el puerto de la izquierda en
  `compose.yaml`.
- **`/salud` dice `"sin clave"`.** Es normal si dejaste `GEMINI_API_KEY`
  vacía en `.env` con `MODELO=simulado`.
- **La interfaz responde `502`.** La API no está disponible o aún no pasa
  su healthcheck: revisa `docker compose logs api`.

## Verificación cruzada

El registro de la revisión del despliegue está en
`docs/verificacion_cruzada.md`.
