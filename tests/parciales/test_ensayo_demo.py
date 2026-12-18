import ensayo_demo as e


def test_evaluar_acepta_respuesta_esperada():
    ok, _ = e.evaluar(e.PASOS[0], 200, '{"modelo_activo":"simulado"}', 0.1)
    assert ok


def test_evaluar_rechaza_estado_distinto():
    ok, evidencia = e.evaluar(e.PASOS[0], 500, '{"modelo_activo":"simulado"}', 0.1)
    assert not ok
    assert "500" in evidencia


def test_evaluar_rechaza_texto_ausente():
    ok, evidencia = e.evaluar(e.PASOS[0], 200, '{"estado":"ok"}', 0.1)
    assert not ok
    assert "modelo_activo" in evidencia


def test_evaluar_rechaza_respuesta_lenta():
    ok, evidencia = e.evaluar(
        e.PASOS[0], 200, '{"modelo_activo":"simulado"}', 3.5
    )
    assert not ok
    assert "tope" in evidencia


def test_si_el_servicio_no_arranca_ningun_paso_pasa_en_vacio():
    resultados, _, _ = e.ensayar({"con_modelo": None, "sin_modelo": None})
    assert len(resultados) == len(e.PASOS)
    assert not any(ok for _, _, ok, _ in resultados)


def test_hablar_mas_de_la_cuenta_no_cabe():
    ok, _ = e.tiempo(habla=70, servicio=0.0)
    assert not ok
    ok, _ = e.tiempo(habla=40, servicio=0.0)
    assert ok
