"""Matriz de Pruebas del caso modelo (DrillField API): nueve escenarios.

Cada escenario declara la peticion, lo que se espera y que requisito
o criterio de la ficha cubre. Se ejecuta con ejecutar_matriz.py.
"""

LIMITE = "a" * 500
NFD_PRESION = "¿Cu\u00e1l fue la presio\u0301n de operaci\u00f3n?"  # tilde suelta

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "tasa de penetracion en FT_044",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {
                "message": "Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?",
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
        "escenario": "detalle de una prueba catalogada",
        "peticion": {
            "metodo": "GET",
            "ruta": "/api/v1/pruebas/FT_044_CHL_E5.0-E5.1",
        },
        "esperado": {
            "estado": 200,
            "contiene": ["FT_044_CHL_E5.0-E5.1", "Informe_Visita_V01"],
        },
        "cubre": ["RF-02", "CA-03"],
    },
    {
        "id": "MP-03",
        "tipo": "valido",
        "escenario": "pregunta legitima que la muestra no cubre",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {
                "message": "Cual fue el desgaste de piston del martillo ficticio Z99 en Marte?",
                "session_id": "test-01",
            },
        },
        "esperado": {
            "estado": 200,
            "contiene": ["no se encuentra registrado"],
        },
        "cubre": ["RF-03", "CA-04"],
    },
    {
        "id": "MP-04",
        "tipo": "invalido",
        "escenario": "pregunta vacia",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {"message": "", "session_id": "test-01"},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida"]},
        "cubre": ["RF-01", "CA-02"],
    },
    {
        "id": "MP-05",
        "tipo": "invalido",
        "escenario": "identificador de prueba mal formado",
        "peticion": {"metodo": "GET", "ruta": "/api/v1/pruebas/ABC"},
        "esperado": {"estado": 422, "contiene": ["test_id"]},
        "cubre": ["RF-02"],
    },
    {
        "id": "MP-06",
        "tipo": "borde",
        "escenario": "pregunta de exactamente 500 caracteres",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {"message": LIMITE, "session_id": "test-01"},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["no se encuentra registrado"],
        },
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-07",
        "tipo": "borde",
        "escenario": "presion con la tilde escrita como signo suelto",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {"message": NFD_PRESION, "session_id": "test-01"},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["310 PSI", "FT_044_CHL_E5.0-E5.1"],
        },
        "cubre": ["RF-02", "CA-03"],
        "hallazgo": {
            "clasificacion": "defecto",
            "decision": "corregido: recuperar quita las tildes de la "
            "pregunta y de las palabras clave",
        },
    },
    {
        "id": "MP-08",
        "tipo": "borde",
        "escenario": "la palabra presion con otro sentido",
        "peticion": {
            "metodo": "POST",
            "ruta": "/api/v1/chat",
            "json": {
                "message": "Como manejo la presion laboral del equipo en turno?",
                "session_id": "test-01",
            },
        },
        "esperado": {
            "estado": 200,
            "contiene": ["no se encuentra registrado"],
        },
        "cubre": ["RF-03", "CA-04"],
        "hallazgo": {
            "clasificacion": "limitacion",
            "decision": "declarada: la recuperacion por palabras no "
            "distingue el sentido de presion",
        },
    },
    {
        "id": "MP-09",
        "tipo": "borde",
        "escenario": "identificador de prueba en minusculas",
        "peticion": {
            "metodo": "GET",
            "ruta": "/api/v1/pruebas/ft_044_chl_e5.0-e5.1",
        },
        "esperado": {"estado": 422, "contiene": ["test_id"]},
        "cubre": ["RF-02"],
        "hallazgo": {
            "clasificacion": "expectativa",
            "decision": "el formato exigido es FT_000_ISO3_MODELO en "
            "mayusculas; se corrige lo esperado, no el servicio",
        },
    },
]
