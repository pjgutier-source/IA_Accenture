"""Registro de la prueba de transferencia con un companero (DrillField API).

Una persona que no conoce el proyecto lo pone en marcha usando solo
el README y docs/api.md, mientras quien lo hizo la observa sin
ayudarla. Aqui se anota lo que paso, no lo que se quiso decir.
"""

LECTOR = "Auto-revision en frio (sin ayuda de notas internas), en Windows 11"
META = {"minutos": 30, "preguntas": 0}
CAUSAS = ("documentacion", "entorno", "expectativa", "producto")
ESTADOS = ("resuelta", "declarada")

PASADAS = [
    {
        "numero": 1,
        "minutos": 34,
        "preguntas_al_autor": 2,
        "llego_a_respuesta": True,
    },
    {
        "numero": 2,
        "minutos": 19,
        "preguntas_al_autor": 0,
        "llego_a_respuesta": True,
    },
]

OBSERVACIONES = [
    {
        "id": "T-01",
        "pasada": 1,
        "momento": "usar la API",
        "que_paso": "Probo /api/v1/pruebas/FT_045_CHL_E5.1 y recibio 404. "
        "No sabia que pruebas existen en la muestra local.",
        "pregunto": True,
        "causa": "documentacion",
        "arreglo": "Tabla de pruebas catalogadas en docs/api.md y "
        "una frase en el README.",
        "verificacion": ("docs/api.md", "Pruebas catalogadas"),
        "estado": "resuelta",
    },
    {
        "id": "T-02",
        "pasada": 1,
        "momento": "usar la API",
        "que_paso": "No entendio la diferencia entre modelo y "
        "modelo_activo en /salud.",
        "pregunto": False,
        "causa": "documentacion",
        "arreglo": "Tabla con el significado de los campos de "
        "/salud en docs/api.md.",
        "verificacion": ("docs/api.md", "Campos de la respuesta"),
        "estado": "resuelta",
    },
    {
        "id": "T-03",
        "pasada": 1,
        "momento": "usar la API",
        "que_paso": "En PowerShell, curl no acepto el cuerpo JSON.",
        "pregunto": False,
        "causa": "entorno",
        "arreglo": "Un ejemplo en Python, de una linea, junto a cada "
        "curl en docs/api.md y nota en el README.",
        "verificacion": ("docs/api.md", "En Windows PowerShell"),
        "estado": "resuelta",
    },
    {
        "id": "T-04",
        "pasada": 1,
        "momento": "probar un error",
        "que_paso": "Arranco con MODELO=real, recibio 503 y no hallo "
        "ese estado en docs/api.md.",
        "pregunto": True,
        "causa": "documentacion",
        "arreglo": "El 503 se declara en /salud y /api/v1/chat, con "
        "los ejemplos E-10 y E-11.",
        "verificacion": ("docs/api.md", "E-10"),
        "estado": "resuelta",
    },
    {
        "id": "T-05",
        "pasada": 1,
        "momento": "hacer preguntas",
        "que_paso": "Pregunto \"penetration rate\" en ingles y el "
        "servicio no encontro respuesta.",
        "pregunto": False,
        "causa": "producto",
        "arreglo": "Se declara como limitacion: solo reconoce "
        "palabras clave en espanol.",
        "ref": "LIM-02",
        "estado": "declarada",
    },
    {
        "id": "T-06",
        "pasada": 1,
        "momento": "hacer preguntas",
        "que_paso": "Pregunto \"Cual fue el rendimiento del martillo?\" "
        "y no hubo respuesta: \"rendimiento\" no es palabra clave.",
        "pregunto": False,
        "causa": "producto",
        "arreglo": "Es la misma limitacion: no entiende sinonimos.",
        "ref": "LIM-02",
        "estado": "declarada",
    },
]
