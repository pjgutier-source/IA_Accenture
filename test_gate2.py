import logging
from servicio_rag import cargar_indice, responder
from grafo_supervision import app_despliegue

# Dato sensible de prueba que NUNCA debe aparecer en los logs
CORREO = "supervisor.faena@example.com"
PREGUNTA = "Cual es la durabilidad del modelo de bit medio? Notificar a " + CORREO

# Inicializacion del servicio persistido
vectorstore, estado_indice = cargar_indice()


def ejecutar_servicio(pregunta):
    resultado = responder(pregunta, vectorstore, estado_indice)
    return resultado["respuesta"], resultado["fuentes"]


def crear_supervision():
    return app_despliegue, {"huella_nueva": "670b468eb1ed", "aprobado": False}


def test_1_pipeline_sin_excepciones():
    respuesta, _ = ejecutar_servicio(PREGUNTA)
    assert respuesta.strip(), "el servicio devolvio una respuesta vacia"


def test_2_respuesta_cita_fuente():
    respuesta, fuentes = ejecutar_servicio(PREGUNTA)
    assert fuentes, "el servicio no devolvio ninguna fuente"
    assert any(f in respuesta for f in fuentes), "la respuesta no menciona su fuente"


def test_3_logs_sin_contenido_crudo(caplog):
    with caplog.at_level(logging.DEBUG):
        ejecutar_servicio(PREGUNTA)
    texto_logs = " ".join(r.getMessage() + " " + str(r.__dict__) for r in caplog.records)
    assert CORREO not in texto_logs, "un dato sensible aparece en los logs"
    assert PREGUNTA not in texto_logs, "la consulta completa aparece en los logs"


def test_4_supervision_pausa_y_reanuda():
    from langgraph.types import Command
    app, entrada = crear_supervision()
    config = {"configurable": {"thread_id": "test-gate2"}}
    pausado = app.invoke(entrada, config=config)
    assert "__interrupt__" in pausado, "el grafo no se detuvo en el punto de supervision"
    final = app.invoke(Command(resume=True), config=config)
    assert "__interrupt__" not in final, "el grafo sigue pausado despues de reanudar"
    assert final["aprobado"] is True, "la decision no quedo registrada"
