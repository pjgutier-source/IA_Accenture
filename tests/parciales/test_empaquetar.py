from servicio.cadena import empaquetar


def test_devuelve_texto_y_fuentes():
    fragmentos = [{"fuente": "informe.docx", "texto": "Dato"}]
    texto, fuentes = empaquetar("Respuesta", fragmentos)
    assert texto == "Respuesta"
    assert fuentes == ["informe.docx"]


def test_no_repite_fuentes():
    fragmentos = [
        {"fuente": "informe.docx", "texto": "Dato 1"},
        {"fuente": "informe.docx", "texto": "Dato 2"},
        {"fuente": "manual.docx", "texto": "Dato 3"},
    ]
    _, fuentes = empaquetar("Respuesta", fragmentos)
    assert fuentes == ["informe.docx", "manual.docx"]


def test_sin_fragmentos_devuelve_lista_vacia():
    texto, fuentes = empaquetar("Sin datos", [])
    assert texto == "Sin datos"
    assert fuentes == []


def test_contrato_fuentes_es_lista_de_textos():
    _, fuentes = empaquetar("Ok", [{"fuente": "a.docx", "texto": "x"}])
    assert isinstance(fuentes, list)
    assert all(isinstance(f, str) for f in fuentes)
