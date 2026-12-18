"""
Cadena modular de consulta documental - DrillField API.
Separa recuperacion, armado de prompt, generacion y empaquetado para pruebas parciales.
"""

import logging
import unicodedata

from servicio import config, corpus, fundamentacion, seguridad, vectorstore
from servicio.contratos import Fragmento, exigir

logger = logging.getLogger("servicio")

_TEXTO_FT044 = corpus.parrafo_de(
    "Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx", 1
) or (
    "Según el registro de la prueba FT_044_CHL_E5.0-E5.1 "
    "(fuente: Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx), la tasa de "
    "penetración promedio registrada fue de 18,4 m/h a una presión de "
    "operación de 310 PSI con desgaste de pistón dentro de tolerancia."
)

_TEXTO_MANUAL = corpus.parrafo_de(
    "Manual_Operacion_Mantenimiento_DTH.docx", 1
) or (
    "Según el Manual_Operacion_Mantenimiento_DTH.docx, el rango óptimo de "
    "velocidad anular para evacuación de detritos es de 1.220 a 2.130 m/min."
)

_TEXTO_FT051 = corpus.parrafo_de(
    "Informe_Visita_V01_FT_051_USA_P4SHQ.docx", 1
) or (
    "Según el registro de la prueba FT_051_USA_P4SHQ "
    "(fuente: Informe_Visita_V01_FT_051_USA_P4SHQ.docx), el martillo modelo "
    "P4SHQ registró una tasa de penetración promedio de 21,6 m/h a una presión "
    "de operación de 295 PSI tras 950 m perforados en roca granítica de muestra."
)

MUESTRA_PRUEBAS = [
    {
        "test_id": "FT_044_CHL_E5.0-E5.1",
        "fuente": "Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx",
        "palabras": (
            "ft_044",
            "e5.0",
            "e5.1",
            "penetraci",
            "rop",
            "presion",
            "presión",
        ),
        "texto": _TEXTO_FT044,
    },
    {
        "test_id": "MANUAL_DTH",
        "fuente": "Manual_Operacion_Mantenimiento_DTH.docx",
        "palabras": (
            "velocidad anular",
            "caudal",
            "detritos",
            "manual",
            "barrido",
            "limpieza",
            "evacuaci",
            "recorte",
        ),
        "texto": _TEXTO_MANUAL,
    },
    {
        "test_id": "FT_051_USA_P4SHQ",
        "fuente": "Informe_Visita_V01_FT_051_USA_P4SHQ.docx",
        "palabras": (
            "ft_051",
            "p4shq",
            "granitica",
        ),
        "texto": _TEXTO_FT051,
    },
]

SIN_INFORMACION = (
    "El dato solicitado no se encuentra registrado en los informes ni "
    "planillas de la muestra local consultada."
)

INSTRUCCION = "Responde usando todo el contexto. Si no alcanza, dilo."


def sin_tildes(texto):
    """Quita las tildes, escritas como letra o como signo suelto."""
    descompuesto = unicodedata.normalize("NFD", texto)
    return "".join(
        c for c in descompuesto if not unicodedata.combining(c)
    )


def recuperar(pregunta):
    """Devuelve los fragmentos del corpus local o del vectorstore ChromaDB."""
    if config.recuperacion_pedida() == "vectorstore":
        try:
            return vectorstore.buscar_similares(pregunta)
        except vectorstore.VectorStoreNoDisponible:
            if not config.respaldo_permitido():
                raise
            logger.warning("vectorstore no disponible; usando recuperacion local")
    consulta = sin_tildes(pregunta.lower())
    return [
        {"fuente": e["fuente"], "texto": e["texto"]}
        for e in MUESTRA_PRUEBAS
        if any(sin_tildes(palabra) in consulta for palabra in e["palabras"])
    ]


def construir_prompt(pregunta, fragmentos):
    """Arma el texto que se le entrega al modelo."""
    contexto = "\n".join(f"- {f['texto']}" for f in fragmentos)
    return (
        f"{INSTRUCCION}\n"
        f"Contexto:\n{contexto}\n"
        f"Pregunta: {pregunta}"
    )


class ModeloSimulado:
    """Modelo sin red ni clave: usa la primera linea, o todas
    si la instruccion pide 'todo el contexto'."""

    nombre = "simulado"

    def generar(self, prompt):
        instruccion, _, resto = prompt.partition("Contexto:\n")
        contexto, _, _ = resto.partition("\nPregunta:")
        lineas = [
            ln[2:] for ln in contexto.splitlines() if ln[:2] == "- "
        ]
        if not lineas:
            return SIN_INFORMACION
        if "todo el contexto" in instruccion:
            return " ".join(lineas)
        return lineas[0]


def empaquetar(texto, fragmentos):
    """Devuelve el texto y los documentos fuente, sin repetir."""
    fuentes = []
    for fragmento in fragmentos:
        if fragmento["fuente"] not in fuentes:
            fuentes.append(fragmento["fuente"])
    return texto, fuentes


def sin_fragmentos_sospechosos(fragmentos):
    """Descarta los fragmentos que traen ordenes como datos."""
    limpios = []
    for f in fragmentos:
        regla = seguridad.detectar_inyeccion(f["texto"])
        if regla:
            logger.warning("fragmento descartado regla=%s", regla)
        else:
            limpios.append(f)
    return limpios


def ejecutar(pregunta, modelo=None):
    modelo = modelo or ModeloSimulado()
    regla = seguridad.detectar_inyeccion(pregunta)
    if regla:
        logger.warning(
            "pregunta rechazada regla=%s longitud=%d",
            regla,
            len(pregunta),
        )
        return seguridad.RECHAZO, []
    fragmentos = recuperar(pregunta)
    exigir(list[Fragmento], fragmentos, "recuperar")
    fragmentos = sin_fragmentos_sospechosos(fragmentos)
    prompt = construir_prompt(pregunta, fragmentos)
    texto = modelo.generar(prompt)
    exigir(str, texto, "generar")
    texto = seguridad.limpiar_salida(texto, internos=[INSTRUCCION])
    problemas = fundamentacion.problemas_de_respaldo(
        texto, fragmentos, SIN_INFORMACION
    )
    if problemas:
        codigos = ",".join(codigo for codigo, _ in problemas)
        logger.warning("respuesta sin respaldo codigos=%s", codigos)
        return SIN_INFORMACION, []
    return empaquetar(texto, fragmentos)
