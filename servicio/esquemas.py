from typing import Any
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        description="Consulta técnica del ingeniero en lenguaje natural.",
        examples=[
            "¿Cuál fue la tasa de penetración registrada en la prueba FT_044_CHL_E5.0-E5.1?"
        ],
    )
    session_id: str = Field(
        default="default",
        description="Identificador de la sesión conversacional.",
        examples=["test-01"],
    )


class ChatResponse(BaseModel):
    response: str = Field(
        description="Respuesta técnica fundamentada con citas o declaración de ausencia de dato."
    )
    session_id: str = Field(
        description="Identificador de la sesión utilizada en la consulta."
    )
    tool_calls_executed: list[str] = Field(
        description="Lista de herramientas ejecutadas para resolver la consulta."
    )
    metrics: dict[str, Any] = Field(
        description="Métricas de observabilidad y FinOps (tokens, latencia y costo estimado en USD)."
    )


class ReportRequest(BaseModel):
    test_id: str = Field(
        description="Código identificador de la prueba en terreno.",
        examples=["FT_044_CHL_E5.0-E5.1"],
    )
    product_model: str = Field(
        description="Modelo del martillo o componente evaluado.",
        examples=["E5.0-E5.1"],
    )
    country_iso3: str = Field(
        description="Código ISO3 del país de la faena.",
        examples=["CHL"],
    )
    rop_avg_mh: float = Field(
        description="Tasa de penetración promedio registrada en m/h.",
        examples=[18.4],
    )
    operating_pressure_psi: float = Field(
        description="Presión de operación promedio en PSI.",
        examples=[310.0],
    )
    conclusions: str = Field(
        description="Resumen técnico y conclusiones de cierre de la prueba.",
        examples=[
            "Desgaste uniforme dentro de tolerancia tras 1.200 m perforados."
        ],
    )


class ReportResponse(BaseModel):
    message: str = Field(
        description="Mensaje de confirmación de generación del informe."
    )
    filename: str = Field(
        description="Nombre del archivo Word (.docx) generado."
    )
    download_url: str = Field(
        description="Ruta relativa para descargar el informe generado."
    )
