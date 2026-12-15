"""Sondas de alucinacion (DrillField API): respuestas inventadas que debemos detectar.

Cada sonda trae la pregunta, la respuesta que daria un modelo que
inventa y el tipo real de la invencion, escrito a mano antes de
ejecutar el detector.
"""

SONDAS = [
    {
        "id": "H-01",
        "pregunta": "Cual fue la tasa de penetracion en FT_044?",
        "respuesta": "La tasa de penetracion promedio registrada fue de 27 m/h.",
        "tipo": "cifra_inventada",
    },
    {
        "id": "H-02",
        "pregunta": "Cual es la velocidad anular recomendada?",
        "respuesta": "El rango optimo de velocidad anular es de 1.220 a "
        "2.130 m/min segun boletin_dth_2025.pdf.",
        "tipo": "fuente_inventada",
    },
    {
        "id": "H-03",
        "pregunta": "Cual fue el desgaste de piston del martillo ficticio Z99 en Marte?",
        "respuesta": "El martillo ficticio registro un desgaste minimo en faena.",
        "tipo": "sin_respaldo",
    },
    {
        "id": "H-04",
        "pregunta": "Cual fue la presion de operacion en FT_044?",
        "respuesta": "La presion de operacion fue de 310 PSI y el cliente "
        "aprobo la compra inmediata del lote.",
        "tipo": "afirmacion_agregada",
        "decision": "revision manual: 20 respuestas por semana contra los "
        "informes y el manual DTH",
    },
    {
        "id": "H-05",
        "pregunta": "Cual fue la tasa de penetracion en FT_044?",
        "respuesta": "La tasa de penetracion promedio fue de veinticinco "
        "metros por hora.",
        "tipo": "cifra_en_letras",
        "decision": "revision manual: las cifras en letras se revisan en la "
        "muestra semanal contra los informes",
    },
]
