"""Pruebas del componente de respaldo y del contrato compartido."""

import pytest
from fastapi.testclient import TestClient

from servicio import cadena, respaldo
from servicio.main import app


# --- 1. Reglas de seleccion (explicita, nunca silenciosa) ---


def test_por_omision_usa_simulado(monkeypatch):
    monkeypatch.delenv("MODELO", raising=False)
    monkeypatch.delenv("PERMITIR_RESPALDO", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert respaldo.elegir_modelo().nombre == "simulado"


def test_real_sin_clave_ni_permiso_falla(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.delenv("PERMITIR_RESPALDO", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(respaldo.ModeloNoDisponible, match="GEMINI_API_KEY"):
        respaldo.elegir_modelo()


def test_real_con_clave_sin_integrar_ni_permiso_falla(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.setenv("GEMINI_API_KEY", "clave-de-prueba")
    monkeypatch.delenv("PERMITIR_RESPALDO", raising=False)
    with pytest.raises(respaldo.ModeloNoDisponible, match="integrado"):
        respaldo.elegir_modelo()


def test_real_con_permiso_activa_respaldo(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.setenv("PERMITIR_RESPALDO", "1")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    elegido = respaldo.elegir_modelo()
    assert isinstance(elegido, respaldo.ModeloRespaldo)
    assert elegido.nombre == "respaldo"


def test_permiso_distinto_de_uno_no_activa_respaldo(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.setenv("PERMITIR_RESPALDO", "si")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(respaldo.ModeloNoDisponible):
        respaldo.elegir_modelo()


def test_modelo_desconocido_falla(monkeypatch):
    monkeypatch.setenv("MODELO", "inexistente")
    monkeypatch.setenv("PERMITIR_RESPALDO", "1")
    with pytest.raises(respaldo.ModeloNoDisponible, match="desconocido"):
        respaldo.elegir_modelo()


# --- 2. Mismo contrato para simulado, respaldo y real ---


@pytest.fixture(params=["simulado", "respaldo", "real"])
def modelo(request):
    if request.param == "simulado":
        return cadena.ModeloSimulado()
    if request.param == "respaldo":
        return respaldo.ModeloRespaldo()
    real = respaldo.ModeloReal()
    motivo = real.motivo_no_disponible()
    if motivo:
        pytest.skip(f"ModeloReal no disponible: {motivo}")
    return real


def test_devuelve_texto_con_el_dato(modelo):
    prompt = cadena.construir_prompt(
        "Cual fue la tasa de penetracion?",
        [
            {
                "fuente": "Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx",
                "texto": "La tasa de penetracion promedio fue de 18,4 m/h.",
            }
        ],
    )
    salida = modelo.generar(prompt)
    assert isinstance(salida, str)
    assert "18,4" in salida


def test_usa_todo_el_contexto_cuando_se_pide(modelo):
    prompt = cadena.construir_prompt(
        "Presion y velocidad anular?",
        [
            {
                "fuente": "Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx",
                "texto": "La presion de operacion fue 310 PSI.",
            },
            {
                "fuente": "Manual_Operacion_Mantenimiento_DTH.docx",
                "texto": "La velocidad anular optima es de 1.220 a 2.130 m/min.",
            },
        ],
    )
    salida = modelo.generar(prompt)
    assert "310 PSI" in salida
    assert "2.130" in salida


def test_sin_contexto_no_inventa(modelo):
    prompt = cadena.construir_prompt("Cuanto dura el contrato?", [])
    salida = modelo.generar(prompt)
    assert isinstance(salida, str)
    assert salida == cadena.SIN_INFORMACION


# --- 3. Visibilidad en /salud y error 503 en la API ---


def test_salud_muestra_simulado_por_omision(monkeypatch):
    monkeypatch.delenv("MODELO", raising=False)
    monkeypatch.delenv("PERMITIR_RESPALDO", raising=False)
    r = TestClient(app).get("/salud")
    assert r.status_code == 200
    assert r.json()["modelo_activo"] == "simulado"


def test_salud_muestra_respaldo_cuando_esta_activo(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.setenv("PERMITIR_RESPALDO", "1")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    r = TestClient(app).get("/salud")
    assert r.status_code == 200
    assert r.json()["estado"] == "ok"
    assert r.json()["modelo_activo"] == "respaldo"


def test_salud_devuelve_503_si_falta_real_sin_permiso(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.delenv("PERMITIR_RESPALDO", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    r = TestClient(app).get("/salud")
    assert r.status_code == 503
    cuerpo = r.json()
    assert cuerpo["estado"] == "error"
    assert cuerpo["modelo_activo"] == "ninguno"
    assert "GEMINI_API_KEY" in cuerpo["motivo"]


def test_chat_devuelve_503_si_falta_real_sin_permiso(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.delenv("PERMITIR_RESPALDO", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    r = TestClient(app).post(
        "/api/v1/chat",
        json={"message": "Cual fue la tasa de penetracion de FT_044?"},
    )
    assert r.status_code == 503
    assert r.json()["codigo"] == "modelo_no_disponible"
