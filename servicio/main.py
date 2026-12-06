from fastapi import FastAPI

from servicio import logica
from servicio.esquemas import (
    ChatRequest,
    ChatResponse,
    ReportRequest,
    ReportResponse,
)

app = FastAPI(
    title="HoplitAPI - Asistente Técnico de Perforación Minera",
    version="0.1.0",
    description=(
        "Servicio REST para consultas técnicas con citas verificables, "
        "preparación de pruebas en faena (WIs) y generación de informes Word (.docx)."
    ),
)


@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    return {"estado": "ok"}


@app.post(
    "/api/v1/chat",
    response_model=ChatResponse,
    tags=["consultas"],
    summary="Consultar pruebas históricas y preparación de pruebas",
)
def consultar_chat(consulta: ChatRequest):
    """Responde consultas técnicas con citas verificables o guía de preparación (WIs)."""
    resultado = logica.responder_chat(consulta.message, consulta.session_id)
    return ChatResponse(**resultado)


@app.post(
    "/api/v1/reports/generate",
    response_model=ReportResponse,
    tags=["informes"],
    summary="Generar informe técnico Word (.docx)",
)
def generar_informe(datos: ReportRequest):
    """Genera un informe técnico .docx con los datos consolidados de la prueba."""
    resultado = logica.generar_informe_docx(datos.model_dump())
    return ReportResponse(**resultado)
