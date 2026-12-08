from servicio.cadena import SIN_INFORMACION, ModeloSimulado


def test_responde_con_la_primera_linea_del_contexto():
    modelo = ModeloSimulado()
    prompt = (
        "Responde solo con el contexto.\n"
        "Contexto:\n- ROP de 18,4 m/h en FT_044.\n"
        "Pregunta: Cual fue el ROP?"
    )
    assert modelo.generar(prompt) == "ROP de 18,4 m/h en FT_044."


def test_sin_contexto_declara_ausencia_de_informacion():
    modelo = ModeloSimulado()
    prompt = "Responde solo con el contexto.\nContexto:\n\nPregunta: Dato X?"
    assert modelo.generar(prompt) == SIN_INFORMACION


def test_contrato_la_respuesta_es_un_texto():
    modelo = ModeloSimulado()
    prompt = "Contexto:\n- Dato valido\nPregunta: Consulta?"
    assert isinstance(modelo.generar(prompt), str)


def test_con_la_instruccion_de_todo_el_contexto_junta_las_lineas():
    prompt = (
        "Usa todo el contexto.\n"
        "Contexto:\n- ROP de 18,4 m/h.\n- Velocidad anular 1.220 a 2.130 m/min.\n"
        "Pregunta: Resumen?"
    )
    assert ModeloSimulado().generar(prompt) == (
        "ROP de 18,4 m/h. Velocidad anular 1.220 a 2.130 m/min."
    )
