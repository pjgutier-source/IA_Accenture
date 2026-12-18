import pytest

from servicio import cadena, corpus, vectorstore


def test_corpus_muestra_carga_los_cinco_documentos():
    docs = corpus.cargar_documentos()
    nombres = {d["fuente"] for d in docs}
    assert len(docs) == 5
    assert "Manual_Operacion_Mantenimiento_DTH.docx" in nombres
    assert "Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx" in nombres
    assert "Informe_Visita_V01_FT_051_USA_P4SHQ.docx" in nombres
    assert "Procedimiento_Pruebas_Terreno_DTH.md" in nombres
    assert "Instrucciones_Trabajo_WI_ROP.md" in nombres


def test_leer_docx_extrae_contenido_tecnico_de_ft044():
    texto = corpus.parrafo_de("Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx", 1)
    assert texto is not None
    assert "18,4 m/h" in texto
    assert "310 PSI" in texto


def test_recuperar_encuentra_segunda_prueba_ft051():
    fragmentos = cadena.recuperar("Cual fue la tasa de penetracion en FT_051?")
    assert any("21,6 m/h" in f["texto"] for f in fragmentos)
    assert any(
        f["fuente"] == "Informe_Visita_V01_FT_051_USA_P4SHQ.docx"
        for f in fragmentos
    )


def test_vectorstore_sin_indice_ni_permiso_falla_a_la_vista(monkeypatch, tmp_path):
    monkeypatch.setenv("RECUPERACION", "vectorstore")
    monkeypatch.delenv("PERMITIR_RESPALDO", raising=False)
    monkeypatch.setattr(
        vectorstore,
        "buscar_similares",
        lambda q: (_ for _ in ()).throw(
            vectorstore.VectorStoreNoDisponible("sin indice")
        ),
    )
    with pytest.raises(vectorstore.VectorStoreNoDisponible):
        cadena.recuperar("velocidad anular")


def test_vectorstore_con_permiso_de_respaldo_cae_a_local(monkeypatch):
    monkeypatch.setenv("RECUPERACION", "vectorstore")
    monkeypatch.setenv("PERMITIR_RESPALDO", "1")
    monkeypatch.setattr(
        vectorstore,
        "buscar_similares",
        lambda q: (_ for _ in ()).throw(
            vectorstore.VectorStoreNoDisponible("sin indice")
        ),
    )
    fragmentos = cadena.recuperar("velocidad anular")
    assert len(fragmentos) == 1
    assert "1.220 a 2.130 m/min" in fragmentos[0]["texto"]


def test_contrato_documentos_tienen_fuente_parrafos_y_texto():
    for doc in corpus.cargar_documentos():
        assert set(doc) == {"fuente", "parrafos", "texto"}
        assert isinstance(doc["fuente"], str)
        assert isinstance(doc["parrafos"], list) and doc["parrafos"]
        assert isinstance(doc["texto"], str) and doc["texto"]
