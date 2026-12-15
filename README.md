# DrillField API

Servicio REST de asistencia técnica en perforación minera que responde
consultas sobre pruebas en terreno con citas verificables, orienta la
preparación de pruebas (WI-01 a WI-09), genera informes técnicos Word
(`.docx`) y expone una interfaz web mínima para probarlo. Opera sobre
una muestra local no confidencial.

## Requisitos

- Docker con Compose. Comprueba con `docker compose version`.
- Los puertos `8000` y `8080` libres en tu equipo.
- Opcional, para ejecutar verificadores locales: Python 3.10 o superior
  y las librerías de `requirements-dev.txt`.

## Configuración

1. Copia el archivo de ejemplo:
   - En macOS/Linux: `cp .env.example .env`
   - En Windows PowerShell: `Copy-Item .env.example .env`
2. Completa los valores en `.env`. El archivo `.env` no se sube a git.

- `GEMINI_API_KEY` (secreto): clave de la API de Gemini. Puede quedar
  vacía: el servicio arranca igual y `/salud` informa `"sin clave"`.
- `ENTORNO` (configuración): `desarrollo` o `produccion`. Por omisión,
  `desarrollo`.

## Cómo arrancar

```bash
docker compose up -d --build
```

Cuando termine, la solución queda disponible en estas direcciones:

- API y documentación OpenAPI (Swagger): http://127.0.0.1:8000/docs
- Interfaz web: http://127.0.0.1:8080

## Cómo comprobar que funciona

1. `docker compose ps` debe mostrar `api` e `interfaz` en estado `healthy`.
2. Abre http://127.0.0.1:8080, escribe
   `Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?`
   y pulsa **Preguntar**: debe aparecer una respuesta JSON citando
   `FT_044_CHL_E5.0-E5.1`.
3. Opcional, con el entorno virtual activo:
   - `python verificar_dockerfile.py` y `python verificar_dockerfile.py interfaz/Dockerfile`
     deben terminar con `7 de 7 reglas cumplidas`.
   - `python buscar_secretos.py drillfield-api/api:0.3` debe terminar con
     `5 de 5 comprobaciones cumplidas`.
   - `python verificar_stack.py` debe terminar con
     `7 de 7 comprobaciones cumplidas`.
   - `python verificar_entrega.py` debe terminar con
     `7 de 7 comprobaciones cumplidas`.

## Cómo detener

```bash
docker compose down
```

## Problemas frecuentes

- **`Bind for 0.0.0.0:8000 failed: port is already allocated.`** Otro
  programa o contenedor usa el puerto `8000` (o `8080`). Detenlo o
  cambia el número de la izquierda en `ports` dentro de `compose.yaml`.
- **`/salud` dice `"sin clave"`.** Es normal si dejaste `GEMINI_API_KEY`
  vacía en `.env`. Si la agregas después, recrea los contenedores con
  `docker compose up -d`.
- **La interfaz responde `502`.** La API no está disponible o aún no
  pasa su healthcheck: revisa `docker compose logs api`.

## Limitaciones conocidas

- **La recuperación por palabras no distingue el sentido.** Una
  pregunta como `"Como manejo la presion laboral del equipo en turno?"`
  contiene `"presion"` y recibe el registro de `FT_044_CHL_E5.0-E5.1`
  sobre presión de operación (`310 PSI`). Escenario `MP-08` de
  `docs/matriz_modelo.md`, clasificado como limitación.

## Verificación cruzada

El registro de la revisión del despliegue está en
`docs/verificacion_cruzada.md`.
