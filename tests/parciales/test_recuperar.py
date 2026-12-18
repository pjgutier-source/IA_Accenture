from servicio.cadena import recuperar


def test_consulta_ft044_trae_fragmento_de_prueba():
    fragmentos = recuperar("Cual fue la tasa de penetracion en FT_044?")
    assert len(fragmentos) == 1
    assert "FT_044_CHL_E5.0-E5.1" in fragmentos[0]["texto"]


def test_consulta_velocidad_anular_trae_manual_dth():
    fragmentos = recuperar("Cual es la velocidad anular recomendada?")
    assert len(fragmentos) == 1
    assert "Manual_Operacion_Mantenimiento_DTH.docx" in fragmentos[0]["fuente"]


def test_pregunta_fuera_de_la_muestra_no_trae_nada():
    assert recuperar("Desgaste del martillo Z99 en Marte?") == []


def test_no_distingue_mayusculas():
    assert recuperar("FT_044") == recuperar("ft_044")


def test_contrato_cada_fragmento_tiene_fuente_y_texto():
    for pregunta in ("FT_044", "velocidad anular", "FT_044 y manual"):
        for fragmento in recuperar(pregunta):
            assert set(fragmento) == {"fuente", "texto"}
            assert all(isinstance(v, str) for v in fragmento.values())


def test_presion_con_tilde_y_limpieza_traen_sus_fragmentos():
    f_presion = recuperar("¿Cuál fue la presión de operación registrada?")
    assert len(f_presion) == 1
    assert "310 PSI" in f_presion[0]["texto"]
    f_limpieza = recuperar("¿Qué velocidad de barrido se recomienda para limpieza de pozo?")
    assert len(f_limpieza) == 1
    assert "1.220 a 2.130 m/min" in f_limpieza[0]["texto"]


def test_evacuacion_recortes_trae_manual_dth():
    fragmentos = recuperar("¿Qué evacuación de recortes recomienda para el pozo?")
    assert len(fragmentos) == 1
    assert "Manual_Operacion_Mantenimiento_DTH.docx" in fragmentos[0]["fuente"]


def test_tilde_como_signo_suelto_se_trata_como_tilde():
    suelta = "Cual fue la presio\u0301n de operacion?"
    unida = "Cual fue la presi\u00f3n de operacion?"
    assert recuperar(suelta) == recuperar(unida) != []


def test_limitacion_lim_02_otro_idioma_y_sinonimos():
    """Documenta lo que no hace: ver LIM-02 en docs/limitaciones.md."""
    assert recuperar("penetration rate") == []
    assert recuperar("Cual fue el rendimiento del martillo?") == []
