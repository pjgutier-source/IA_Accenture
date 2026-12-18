from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from fastapi.responses import JSONResponse

from servicio import config, logica, respaldo
from servicio.errores import registrar
from servicio.esquemas import (
    ChatRequest,
    ChatResponse,
    ErrorRespuesta,
    PruebaDetalle,
    ReportRequest,
    ReportResponse,
)

app = FastAPI(
    title="DrillField API - Asistente Técnico de Perforación Minera",
    version="0.2.0",
    description=(
        "Servicio REST para consultas técnicas con citas verificables, "
        "preparación de pruebas en faena (WIs) y generación de informes Word (.docx)."
    ),
)
registrar(app)

ERROR_422 = {
    422: {"model": ErrorRespuesta, "description": "Entrada invalida."},
}
ERROR_503 = {
    503: {
        "model": ErrorRespuesta,
        "description": "El modelo no esta disponible.",
    },
}
ERRORES_CHAT = {**ERROR_422, **ERROR_503}
ERRORES_RECURSO = {
    404: {"model": ErrorRespuesta, "description": "El recurso no existe."},
    422: {"model": ErrorRespuesta, "description": "Entrada invalida."},
}


@app.get(
    "/salud",
    tags=["sistema"],
    summary="Comprobar el servicio",
    responses=ERROR_503,
)
def salud():
    clave = (
        "configurado" if config.modelo_configurado() else "sin clave"
    )
    try:
        activo = respaldo.elegir_modelo().nombre
    except respaldo.ModeloNoDisponible as error:
        return JSONResponse(
            status_code=503,
            content={
                "estado": "error",
                "modelo_activo": "ninguno",
                "motivo": str(error),
                "entorno": config.entorno(),
                "modelo": clave,
            },
        )
    return {
        "estado": "ok",
        "modelo_activo": activo,
        "entorno": config.entorno(),
        "modelo": clave,
    }


@app.post(
    "/api/v1/chat",
    response_model=ChatResponse,
    tags=["consultas"],
    summary="Consultar pruebas históricas y preparación de pruebas",
    responses=ERRORES_CHAT,
)
def consultar_chat(consulta: ChatRequest):
    """Responde consultas técnicas con citas verificables o guía de preparación (WIs)."""
    resultado = logica.responder_chat(consulta.message, consulta.session_id)
    return ChatResponse(**resultado)


@app.get(
    "/api/v1/pruebas/{test_id}",
    response_model=PruebaDetalle,
    tags=["pruebas"],
    summary="Consultar el detalle de una prueba catalogada",
    responses=ERRORES_RECURSO,
)
def consultar_prueba(
    test_id: Annotated[
        str,
        Path(
            pattern=r"^FT_\d{3}_[A-Z]{3}_[A-Za-z0-9._-]+$",
            description="Identificador con formato FT_000_ISO3_MODELO.",
            examples=["FT_044_CHL_E5.0-E5.1"],
        ),
    ],
):
    """Devuelve el registro de la prueba en la muestra local o 404 si no existe."""
    prueba = logica.obtener_prueba(test_id)
    if prueba is None:
        raise HTTPException(404, f"No existe la prueba {test_id}.")
    return PruebaDetalle(**prueba)


@app.post(
    "/api/v1/reports/generate",
    response_model=ReportResponse,
    tags=["informes"],
    summary="Generar informe técnico Word (.docx)",
    responses=ERROR_422,
)
def generar_informe(datos: ReportRequest):
    """Genera un informe técnico .docx con los datos consolidados de la prueba."""
    resultado = logica.generar_informe_docx(datos.model_dump())
    return ReportResponse(**resultado)
