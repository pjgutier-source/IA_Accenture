from servicio.cadena import construir_prompt, ejecutar, recuperar


class ModeloEspia:
    """Guarda el prompt que recibe y devuelve una respuesta fija."""

    def __init__(self):
        self.prompts = []

    def generar(self, prompt):
        self.prompts.append(prompt)
        return "respuesta fija"


def test_recuperar_y_construir_prompt_se_entienden():
    pregunta = "Cual fue la tasa de penetracion en FT_044?"
    prompt = construir_prompt(pregunta, recuperar(pregunta))
    assert "FT_044_CHL_E5.0-E5.1" in prompt


def test_el_modelo_recibe_el_contexto_recuperado():
    espia = ModeloEspia()
    ejecutar("Cual es la velocidad anular recomendada?", modelo=espia)
    assert "1.220 a 2.130 m/min" in espia.prompts[0]


def test_cadena_completa_con_el_modelo_simulado():
    texto, fuentes = ejecutar("Cual fue la tasa de penetracion en FT_044?")
    assert "FT_044_CHL_E5.0-E5.1" in texto
    assert fuentes == ["Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx"]


def test_una_pregunta_compuesta_recibe_las_dos_respuestas():
    texto, fuentes = ejecutar(
        "Cual fue el ROP en FT_044 y cual es la velocidad anular recomendada?"
    )
    assert "18,4 m/h" in texto
    assert "1.220 a 2.130 m/min" in texto
    assert len(fuentes) == 2
