"""Ejemplos que ilustran DrillField API. Se ejecutan al generar docs/api.md.

Cada ejemplo es una peticion real: la respuesta que aparece en la
documentacion es la que el servicio devuelve, no una que se escribio
a mano.
"""

EJEMPLOS = [
    {
        "id": "E-01",
        "titulo": "El servicio esta listo",
        "metodo": "GET",
        "ruta": "/salud",
    },
    {
        "id": "E-02",
        "titulo": "Una consulta tecnica que la muestra responde",
        "metodo": "POST",
        "ruta": "/api/v1/chat",
        "json": {
            "message": "Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?",
            "session_id": "test-01",
        },
    },
    {
        "id": "E-03",
        "titulo": "Una consulta legitima que la muestra no cubre",
        "metodo": "POST",
        "ruta": "/api/v1/chat",
        "json": {
            "message": "Cual fue el desgaste de piston del martillo ficticio Z99 en Marte?",
            "session_id": "test-01",
        },
    },
    {
        "id": "E-04",
        "titulo": "Falta el campo message",
        "metodo": "POST",
        "ruta": "/api/v1/chat",
        "json": {"pregunta": "tasa de penetracion"},
    },
    {
        "id": "E-05",
        "titulo": "Una prueba catalogada que existe",
        "metodo": "GET",
        "ruta": "/api/v1/pruebas/FT_044_CHL_E5.0-E5.1",
    },
    {
        "id": "E-06",
        "titulo": "Una prueba con formato valido que no existe",
        "metodo": "GET",
        "ruta": "/api/v1/pruebas/FT_999_CHL_Z99",
    },
    {
        "id": "E-07",
        "titulo": "Un identificador de prueba mal formado",
        "metodo": "GET",
        "ruta": "/api/v1/pruebas/044",
    },
    {
        "id": "E-08",
        "titulo": "Generacion de informe tecnico Word",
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
    {
        "id": "E-09",
        "titulo": "Informe con tasa de penetracion fuera de rango",
        "metodo": "POST",
        "ruta": "/api/v1/reports/generate",
        "json": {
            "test_id": "FT_044_CHL_E5.0-E5.1",
            "product_model": "E5.0-E5.1",
            "country_iso3": "CHL",
            "rop_avg_mh": -5,
            "operating_pressure_psi": 310.0,
            "conclusions": "Desgaste uniforme dentro de tolerancia tras 1.200 m perforados.",
        },
    },
    {
        "id": "E-10",
        "titulo": "El servicio pide un modelo que no esta disponible",
        "metodo": "GET",
        "ruta": "/salud",
        "entorno": {"MODELO": "real", "GEMINI_API_KEY": None},
    },
    {
        "id": "E-11",
        "titulo": "Una consulta cuando el modelo no esta disponible",
        "metodo": "POST",
        "ruta": "/api/v1/chat",
        "json": {
            "message": "Cual fue la tasa de penetracion en la prueba FT_044_CHL_E5.0-E5.1?",
            "session_id": "test-01",
        },
        "entorno": {"MODELO": "real", "GEMINI_API_KEY": None},
    },
]

# Que significa cada campo de la respuesta de /salud.
SALUD_CAMPOS = {
    "estado": "ok si hay un modelo que pueda responder; error si no.",
    "modelo_activo": "Modelo que atiende ahora: simulado, real o "
    "respaldo. Con estado error, ninguno.",
    "entorno": "Valor de ENTORNO: desarrollo o produccion.",
    "modelo": "configurado si hay GEMINI_API_KEY; sin clave si no.",
    "motivo": "Solo con estado error: por que no hay modelo.",
}
