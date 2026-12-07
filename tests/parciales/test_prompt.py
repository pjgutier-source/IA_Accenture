from servicio.cadena import construir_prompt


def test_el_prompt_incluye_la_pregunta_y_el_contexto():
    fragmentos = [{"fuente": "a.docx", "texto": "ROP promedio de 18,4 m/h."}]
    prompt = construir_prompt("Cual fue el ROP?", fragmentos)
    assert "Cual fue el ROP?" in prompt
    assert "ROP promedio de 18,4 m/h." in prompt


def test_varios_fragmentos_van_uno_por_linea():
    fragmentos = [
        {"fuente": "a.docx", "texto": "Fragmento 1"},
        {"fuente": "b.docx", "texto": "Fragmento 2"},
    ]
    prompt = construir_prompt("Pregunta", fragmentos)
    assert "- Fragmento 1\n- Fragmento 2" in prompt


def test_contexto_vacio_mantiene_estructura():
    prompt = construir_prompt("Pregunta sin datos", [])
    assert "Contexto:\n" in prompt
    assert "Pregunta: Pregunta sin datos" in prompt


def test_contrato_el_prompt_es_un_texto():
    prompt = construir_prompt("Pregunta", [])
    assert isinstance(prompt, str)
