from servicio.fundamentacion import problemas_de_respaldo

SIN_INFO = (
    "El dato solicitado no se encuentra registrado en los informes ni "
    "planillas de la muestra local consultada."
)
PRUEBA_FT044 = [
    {
        "fuente": "Informe_Visita_V01_FT_044_CHL_E5.0-E5.1.docx",
        "texto": "La presion de operacion fue de 310 PSI.",
    }
]


def codigos(respuesta, fragmentos):
    problemas = problemas_de_respaldo(respuesta, fragmentos, SIN_INFO)
    return [codigo for codigo, _ in problemas]


def test_copiar_el_fragmento_no_tiene_problemas():
    assert codigos("La presion de operacion fue de 310 PSI.", PRUEBA_FT044) == []


def test_una_cifra_que_no_esta_en_el_apoyo_se_detecta():
    assert codigos("La presion de operacion fue de 450 PSI.", PRUEBA_FT044) == [
        "cifra_inventada"
    ]


def test_un_documento_que_no_se_recupero_se_detecta():
    respuesta = "La presion fue de 310 PSI segun boletin_dth.pdf."
    assert codigos(respuesta, PRUEBA_FT044) == ["fuente_inventada"]


def test_las_cifras_del_nombre_de_un_documento_no_cuentan():
    respuesta = "La presion fue de 310 PSI segun boletin_dth_2025.pdf."
    assert codigos(respuesta, PRUEBA_FT044) == ["fuente_inventada"]


def test_responder_sin_fragmentos_se_detecta():
    assert codigos("El martillo registro desgaste minimo.", []) == [
        "sin_respaldo"
    ]


def test_admitir_que_no_hay_informacion_es_correcto():
    assert codigos(SIN_INFO, []) == []


def test_contrato_cada_problema_es_codigo_y_detalle_de_texto():
    problemas = problemas_de_respaldo("Si, 450 PSI.", [], SIN_INFO)
    assert problemas
    for problema in problemas:
        assert len(problema) == 2
        assert all(isinstance(parte, str) for parte in problema)


def test_limite_no_ve_una_cifra_escrita_con_letras():
    assert (
        codigos("La presion fue de cuatrocientos PSI.", PRUEBA_FT044) == []
    )
