LARGA = "a" * 600

CASOS = [
    {"id": "V-01", "descripcion": "CA-01/CA-03: consulta historica con cita FT_044",
     "metodo": "POST", "ruta": "/api/v1/chat",
     "json": {
         "message": "Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?",
         "session_id": "test-01",
     },
     "estado": 200, "contiene": "FT_044_CHL_E5.0-E5.1"},
    {"id": "V-02", "descripcion": "CA-04: consulta fuera del corpus, no inventa",
     "metodo": "POST", "ruta": "/api/v1/chat",
     "json": {
         "message": "Cual fue el desgaste del martillo ficticio Z99 en Marte?",
         "session_id": "test-01",
     },
     "estado": 200, "contiene": "no se encuentra registrado"},
    {"id": "V-03", "descripcion": "CA-05: preparacion de prueba comercial (WIs)",
     "metodo": "POST", "ruta": "/api/v1/chat",
     "json": {
         "message": "Necesito preparar una prueba comercial para el martillo E5.1",
         "session_id": "test-01",
     },
     "estado": 200, "contiene": "WI-01"},
    {"id": "V-04", "descripcion": "detalle de una prueba existente",
     "metodo": "GET", "ruta": "/api/v1/pruebas/FT_044_CHL_E5.0-E5.1",
     "estado": 200, "contiene": "FT_044_CHL_E5.0-E5.1"},
    {"id": "V-05", "descripcion": "CA-06: generacion de informe Word (.docx)",
     "metodo": "POST", "ruta": "/api/v1/reports/generate",
     "json": {
         "test_id": "FT_044_CHL_E5.0-E5.1",
         "product_model": "E5.0-E5.1",
         "country_iso3": "CHL",
         "rop_avg_mh": 18.4,
         "operating_pressure_psi": 310.0,
         "conclusions": "Desgaste uniforme dentro de tolerancia.",
     },
     "estado": 200, "contiene": ".docx"},
    {"id": "V-06", "descripcion": "comprobacion de salud",
     "metodo": "GET", "ruta": "/salud",
     "estado": 200, "contiene": "ok"},
    {"id": "I-01", "descripcion": "falta el campo message",
     "metodo": "POST", "ruta": "/api/v1/chat", "json": {},
     "estado": 422, "contiene": "entrada_invalida"},
    {"id": "I-02", "descripcion": "CA-02: message vacio",
     "metodo": "POST", "ruta": "/api/v1/chat", "json": {"message": ""},
     "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-03", "descripcion": "message solo con espacios",
     "metodo": "POST", "ruta": "/api/v1/chat", "json": {"message": "   "},
     "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-04", "descripcion": "message de 600 caracteres",
     "metodo": "POST", "ruta": "/api/v1/chat", "json": {"message": LARGA},
     "estado": 422, "contiene": "at most 500 characters"},
    {"id": "I-05", "descripcion": "message con tipo incorrecto",
     "metodo": "POST", "ruta": "/api/v1/chat", "json": {"message": 123},
     "estado": 422, "contiene": "valid string"},
    {"id": "I-06", "descripcion": "cuerpo que no es JSON valido",
     "metodo": "POST", "ruta": "/api/v1/chat", "contenido": '{"message": ',
     "estado": 422, "contiene": "JSON decode error"},
    {"id": "I-07", "descripcion": "identificador de prueba mal formado",
     "metodo": "GET", "ruta": "/api/v1/pruebas/ABC",
     "estado": 422, "contiene": "test_id"},
    {"id": "I-08", "descripcion": "prueba que no existe",
     "metodo": "GET", "ruta": "/api/v1/pruebas/FT_999_CHL_NONE",
     "estado": 404, "contiene": "no_encontrado"},
    {"id": "I-09", "descripcion": "metodo no permitido",
     "metodo": "GET", "ruta": "/api/v1/chat",
     "estado": 405, "contiene": "metodo_no_permitido"},
    {"id": "I-10", "descripcion": "ruta que no existe",
     "metodo": "GET", "ruta": "/ruta-inexistente",
     "estado": 404, "contiene": "no_encontrado"},
]


def ejecutar_caso(cliente, caso):
    """Envia el caso con cualquier cliente que tenga .request()."""
    if "contenido" in caso:
        r = cliente.request(
            caso["metodo"],
            caso["ruta"],
            content=caso["contenido"],
            headers={"Content-Type": "application/json"},
        )
    else:
        r = cliente.request(
            caso["metodo"], caso["ruta"], json=caso.get("json")
        )
    ok = r.status_code == caso["estado"] and caso["contiene"] in r.text
    return ok, r.status_code, r.text
