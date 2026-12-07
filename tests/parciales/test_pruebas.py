from servicio.logica import obtener_prueba


def test_prueba_existente_devuelve_detalle():
    detalle = obtener_prueba("FT_044_CHL_E5.0-E5.1")
    assert detalle is not None
    assert detalle["test_id"] == "FT_044_CHL_E5.0-E5.1"
    assert detalle["archivo"] == "Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx"


def test_prueba_inexistente_devuelve_none():
    assert obtener_prueba("FT_999_CHL_NONE") is None


def test_no_corrige_identificadores_mal_escritos():
    assert obtener_prueba("ft_044_chl_e5.0-e5.1") is None


def test_contrato_el_detalle_es_diccionario_o_none():
    for test_id in ("FT_044_CHL_E5.0-E5.1", "FT_999_CHL_NONE"):
        detalle = obtener_prueba(test_id)
        if detalle is not None:
            assert set(detalle) == {"test_id", "archivo", "resumen"}
            assert all(isinstance(v, str) for v in detalle.values())
