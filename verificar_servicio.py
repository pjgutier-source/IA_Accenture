from pathlib import Path
from fastapi.testclient import TestClient

from servicio.main import app

cliente = TestClient(app)
PREGUNTA_FT = (
    "¿Cuál fue la tasa de penetración registrada en la prueba FT_044_CHL_E5.0-E5.1?"
)


def esquema():
    return cliente.get("/openapi.json").json()


def docs_navegables():
    r = cliente.get("/docs")
    if r.status_code != 200:
        return False, f"/docs responde {r.status_code}"
    return True, f"rutas documentadas: {sorted(esquema()['paths'])}"


def campos_documentados():
    esquemas = esquema()["components"]["schemas"]
    modelos = ("ChatRequest", "ChatResponse", "ReportRequest", "ReportResponse")
    sin = [
        f"{nombre}.{campo}"
        for nombre in modelos
        for campo, datos in esquemas[nombre]["properties"].items()
        if "description" not in datos
    ]
    if sin:
        return False, f"sin descripcion: {sin}"
    return True, "todos los campos tienen descripcion"


def ca_01():
    r = cliente.post(
        "/api/v1/chat",
        json={"message": PREGUNTA_FT, "session_id": "test-01"},
    )
    esperados = {"response", "session_id", "tool_calls_executed", "metrics"}
    ok = r.status_code == 200 and set(r.json()) == esperados
    return ok, f"estado {r.status_code}, campos {sorted(r.json())}"


def ca_02():
    r1 = cliente.post(
        "/api/v1/chat",
        json={"message": "", "session_id": "test-01"},
    )
    r2 = cliente.post(
        "/api/v1/chat",
        json={"message": PREGUNTA_FT, "session_id": "test-01"},
    )
    ok = (
        r1.status_code == 200
        and "válida" in r1.json()["response"].lower()
        and r2.status_code == 200
    )
    return ok, f"vacia: {r1.status_code}, siguiente: {r2.status_code}"


def ca_03():
    r = cliente.post(
        "/api/v1/chat",
        json={"message": PREGUNTA_FT, "session_id": "test-01"},
    )
    texto = r.json()["response"]
    ok = "FT_044_CHL_E5.0-E5.1" in texto
    return ok, f"cita presente: {ok}"


def ca_04():
    r = cliente.post(
        "/api/v1/chat",
        json={
            "message": "¿Cuál fue el desgaste de pistón del martillo ficticio Z99 en Marte?",
            "session_id": "test-01",
        },
    )
    texto = r.json()["response"].lower()
    ok = "no se encuentra registrado" in texto
    return ok, f"respuesta: {r.json()['response'][:65]}"


def ca_05():
    r = cliente.post(
        "/api/v1/chat",
        json={
            "message": "Necesito preparar una prueba comercial para el martillo E5.1",
            "session_id": "test-01",
        },
    )
    texto = r.json()["response"]
    ok = "WI-01" in texto and "WI-09" in texto
    return ok, f"incluye WI-01..WI-09: {ok}"


def ca_06():
    payload = {
        "test_id": "FT_044_CHL_E5.0-E5.1",
        "product_model": "E5.0-E5.1",
        "country_iso3": "CHL",
        "rop_avg_mh": 18.4,
        "operating_pressure_psi": 310.0,
        "conclusions": "Desgaste uniforme dentro de tolerancia.",
    }
    r = cliente.post("/api/v1/reports/generate", json=payload)
    datos = r.json()
    archivo = Path("data/generated_reports") / datos.get("filename", "")
    ok = (
        r.status_code == 200
        and datos.get("filename", "").endswith(".docx")
        and archivo.exists()
    )
    return ok, f"archivo: {datos.get('filename')}, existe: {archivo.exists()}"


COMPROBACIONES = [
    ("DOC-1", "documentacion en /docs", docs_navegables),
    ("DOC-2", "campos documentados", campos_documentados),
    ("CA-01", "respuesta JSON con campos esperados", ca_01),
    ("CA-02", "consulta vacia controlada y servicio activo", ca_02),
    ("CA-03", "cita explicita FT_044_CHL_E5.0-E5.1", ca_03),
    ("CA-04", "dato inexistente: no inventa cifras", ca_04),
    ("CA-05", "preparacion de prueba comercial (WI-01 a WI-09)", ca_05),
    ("CA-06", "generacion de informe Word (.docx)", ca_06),
]


def ejecutar(comprobaciones):
    cumplidas = 0
    for id_, descripcion, prueba in comprobaciones:
        try:
            ok, evidencia = prueba()
        except Exception as error:
            ok = False
            evidencia = f"error: {type(error).__name__}({error})"
        estado = "PASA " if ok else "FALLA"
        print(f"{estado} {id_} {descripcion} -> {evidencia}")
        cumplidas += 1 if ok else 0
    print(
        f"\n{cumplidas} de {len(comprobaciones)} comprobaciones cumplidas"
    )
    return cumplidas == len(comprobaciones)


if __name__ == "__main__":
    raise SystemExit(0 if ejecutar(COMPROBACIONES) else 1)



def ca_01():
    r = cliente.post(
        "/api/v1/chat",
        json={"message": PREGUNTA_FT, "session_id": "test-01"},
    )
    esperados = {"response", "session_id", "tool_calls_executed", "metrics"}
    ok = r.status_code == 200 and set(r.json()) == esperados
    return ok, f"estado {r.status_code}, campos {sorted(r.json())}"


def ca_02():
    r1 = cliente.post(
        "/api/v1/chat",
        json={"message": "", "session_id": "test-01"},
    )
    r2 = cliente.post(
        "/api/v1/chat",
        json={"message": PREGUNTA_FT, "session_id": "test-01"},
    )
    ok = (
        r1.status_code == 200
        and "válida" in r1.json()["response"].lower()
        and r2.status_code == 200
    )
    return ok, f"vacia: {r1.status_code}, siguiente: {r2.status_code}"


def ca_03():
    r = cliente.post(
        "/api/v1/chat",
        json={"message": PREGUNTA_FT, "session_id": "test-01"},
    )
    texto = r.json()["response"]
    ok = "FT_044_CHL_E5.0-E5.1" in texto
    return ok, f"cita presente: {ok}"


def ca_04():
    r = cliente.post(
        "/api/v1/chat",
        json={
            "message": "¿Cuál fue el desgaste de pistón del martillo ficticio Z99 en Marte?",
            "session_id": "test-01",
        },
    )
    texto = r.json()["response"].lower()
    ok = "no se encuentra registrado" in texto
    return ok, f"respuesta: {r.json()['response'][:65]}"


def ca_05():
    r = cliente.post(
        "/api/v1/chat",
        json={
            "message": "Necesito preparar una prueba comercial para el martillo E5.1",
            "session_id": "test-01",
        },
    )
    texto = r.json()["response"]
    ok = "WI-01" in texto and "WI-09" in texto
    return ok, f"incluye WI-01..WI-09: {ok}"


def ca_06():
    payload = {
        "test_id": "FT_044_CHL_E5.0-E5.1",
        "product_model": "E5.0-E5.1",
        "country_iso3": "CHL",
        "rop_avg_mh": 18.4,
        "operating_pressure_psi": 310.0,
        "conclusions": "Desgaste uniforme dentro de tolerancia.",
    }
    r = cliente.post("/api/v1/reports/generate", json=payload)
    datos = r.json()
    archivo = Path("data/generated_reports") / datos.get("filename", "")
    ok = (
        r.status_code == 200
        and datos.get("filename", "").endswith(".docx")
        and archivo.exists()
    )
    return ok, f"archivo: {datos.get('filename')}, existe: {archivo.exists()}"


COMPROBACIONES = [
    ("DOC-1", "documentacion en /docs", docs_navegables),
    ("DOC-2", "campos documentados", campos_documentados),
    ("CA-01", "respuesta JSON con campos esperados", ca_01),
    ("CA-02", "consulta vacia controlada y servicio activo", ca_02),
    ("CA-03", "cita explicita FT_044_CHL_E5.0-E5.1", ca_03),
    ("CA-04", "dato inexistente: no inventa cifras", ca_04),
    ("CA-05", "preparacion de prueba comercial (WI-01 a WI-09)", ca_05),
    ("CA-06", "generacion de informe Word (.docx)", ca_06),
]


def ejecutar(comprobaciones):
    cumplidas = 0
    for id_, descripcion, prueba in comprobaciones:
        try:
            ok, evidencia = prueba()
        except Exception as error:
            ok = False
            evidencia = f"error: {type(error).__name__}({error})"
        estado = "PASA " if ok else "FALLA"
        print(f"{estado} {id_} {descripcion} -> {evidencia}")
        cumplidas += 1 if ok else 0
    print(
        f"\n{cumplidas} de {len(comprobaciones)} comprobaciones cumplidas"
    )
    return cumplidas == len(comprobaciones)


if __name__ == "__main__":
    raise SystemExit(0 if ejecutar(COMPROBACIONES) else 1)