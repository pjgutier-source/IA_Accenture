from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(
        min_length=3,
        max_length=500,
        description="Consulta técnica del ingeniero en lenguaje natural, entre 3 y 500 caracteres.",
        examples=[
            "¿Cuál fue la tasa de penetración registrada en la prueba FT_044_CHL_E5.0-E5.1?"
        ],
    )
    session_id: str = Field(
        default="default",
        min_length=1,
        max_length=64,
        pattern=r"^[a-zA-Z0-9_-]+$",
        description="Identificador de sesión (1 a 64 caracteres alfanuméricos, guion o guion bajo).",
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
    model_config = ConfigDict(str_strip_whitespace=True)

    test_id: str = Field(
        pattern=r"^FT_\d{3}_[A-Z]{3}_[A-Za-z0-9._-]+$",
        description="Código identificador de la prueba con formato FT_000_ISO3_MODELO.",
        examples=["FT_044_CHL_E5.0-E5.1"],
    )
    product_model: str = Field(
        min_length=2,
        max_length=50,
        description="Modelo del martillo o componente evaluado (2 a 50 caracteres).",
        examples=["E5.0-E5.1"],
    )
    country_iso3: str = Field(
        pattern=r"^[A-Z]{3}$",
        description="Código ISO3 del país de la faena (3 letras mayúsculas).",
        examples=["CHL"],
    )
    rop_avg_mh: float = Field(
        gt=0,
        le=200,
        description="Tasa de penetración promedio registrada en m/h (mayor a 0 y hasta 200).",
        examples=[18.4],
    )
    operating_pressure_psi: float = Field(
        gt=0,
        le=1000,
        description="Presión de operación promedio en PSI (mayor a 0 y hasta 1000).",
        examples=[310.0],
    )
    conclusions: str = Field(
        min_length=10,
        max_length=2000,
        description="Resumen técnico y conclusiones de cierre (10 a 2000 caracteres).",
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


class PruebaDetalle(BaseModel):
    test_id: str = Field(description="Código identificador de la prueba en terreno.")
    archivo: str = Field(description="Nombre del archivo fuente en la muestra local.")
    resumen: str = Field(description="Resumen técnico registrado de la prueba.")


class CampoInvalido(BaseModel):
    campo: str = Field(description="Campo que no cumple la regla de validación.")
    problema: str = Field(description="Regla de validación incumplida.")


class ErrorRespuesta(BaseModel):
    codigo: str = Field(description="Código estable del error.")
    mensaje: str = Field(description="Explicación legible del error.")
    campos: list[CampoInvalido] | None = Field(
        default=None, description="Detalle por campo, si aplica."
    )
