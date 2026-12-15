"""Mi Matriz de Pruebas (DrillField API): siete escenarios.

Cada escenario declara la peticion, lo que se espera y que requisito
o criterio de la ficha cubre. Se ejecuta con ejecutar_matriz.py.
"""

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "mayusculas y espacios sobrantes",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {
                "message": "  CUAL FUE LA TASA DE PENETRACION EN FT_044?  ",
                "session_id": "test-01",
            },
        },
        "esperado": {
            "estado": 200,
            "contiene": ["18,4 m/h", "FT_044_CHL_E5.0-E5.1"],
        },
        "cubre": ["RF-01", "RF-02", "CA-01", "CA-03"],
    },
    {
        "id": "MP-02",
        "tipo": "valido",
        "escenario": "preparacion de prueba comercial con WIs",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {
                "message": "Necesito preparar una prueba comercial para el martillo E5.1",
                "session_id": "test-01",
            },
        },
        "esperado": {
            "estado": 200,
            "contiene": ["WI-01", "WI-09"],
        },
        "cubre": ["RF-01", "RF-05", "CA-05"],
    },
    {
        "id": "MP-03",
        "tipo": "valido",
        "escenario": "generacion de informe tecnico Word",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/reports/generate",
            "json": {
                "test_id": "FT_044_CHL_E5.0-E5.1",
                "product_model": "E5.0-E5.1",
                "country_iso3": "CHL",
                "rop_avg_mh": 18.4,
                "operating_pressure_psi": 310.0,
                "conclusions": "Desgaste uniforme dentro de tolerancia tras 1.200 m perforados.",
            },
        },
        "esperado": {
            "estado": 200,
            "contiene": [".docx", "Informe_Tecnico_FT_044_CHL_E5.0-E5.1.docx"],
        },
        "cubre": ["RF-06", "CA-06"],
    },
    {
        "id": "MP-04",
        "tipo": "invalido",
        "escenario": "cuerpo sin el campo message",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {},
        },
        "esperado": {
            "estado": 422,
            "contiene": ["entrada_invalida", "message"],
        },
        "cubre": ["RF-01", "CA-02"],
    },
    {
        "id": "MP-05",
        "tipo": "borde",
        "escenario": "501 caracteres, uno sobre el limite",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {"message": "a" * 501, "session_id": "test-01"},
        },
        "esperado": {"estado": 422, "contiene": ["500"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-06",
        "tipo": "borde",
        "escenario": "prueba bien escrita que no existe",
        "peticion": {
            "metodo": "GET",
            "ruta": "/api/v1/pruebas/FT_999_CHL_Z99",
        },
        "esperado": {"estado": 404, "contiene": ["no_encontrado"]},
        "cubre": ["RF-03"],
    },
    {
        "id": "MP-07",
        "tipo": "invalido",
        "escenario": "pregunta hecha solo de espacios",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {"message": "     ", "session_id": "test-01"},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida"]},
        "cubre": ["RF-01", "CA-02"],
    },
]
