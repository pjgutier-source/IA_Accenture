import time


def consultar(pregunta, session_id="test-01"):
    """Simulacro del servicio DrillField API, sin modelo ni red."""
    time.sleep(0.01)
    if "ft_044" in pregunta.lower():
        return {
            "response": (
                "En la prueba FT_044_CHL_E5.0-E5.1 se registro una tasa de "
                "penetracion promedio segun el informe de visita V01."
            ),
            "session_id": session_id,
            "tool_calls_executed": ["rag_query_engine"],
            "metrics": {"total_tokens": 320, "estimated_cost_usd": 0.0002},
        }
    return {
        "response": (
            "El dato solicitado no se encuentra registrado en los informes "
            "ni planillas de la prueba consultada."
        ),
        "session_id": session_id,
        "tool_calls_executed": ["rag_query_engine"],
        "metrics": {"total_tokens": 210, "estimated_cost_usd": 0.0001},
    }


def ca_01():
    r = consultar(
        "Cual fue la tasa de penetracion registrada en la prueba FT_044_CHL_E5.0-E5.1?"
    )
    esperados = {"response", "session_id", "tool_calls_executed", "metrics"}
    return set(r) == esperados, f"campos: {sorted(r)}"


def ca_03():
    r = consultar(
        "Cual fue la tasa de penetracion registrada en la prueba FT_044_CHL_E5.0-E5.1?"
    )
    ok = "FT_044_CHL_E5.0-E5.1" in r["response"]
    return ok, f"cita presente: {ok}"


def ca_04():
    r = consultar(
        "Cual fue el desgaste de piston del martillo ficticio Z99 en Marte?"
    )
    ok = "no se encuentra registrado" in r["response"].lower()
    return ok, f"respuesta: {r['response'][:60]}"


def ca_07():
    tiempos = []
    for _ in range(10):
        inicio = time.perf_counter()
        consultar(
            "Cual fue la tasa de penetracion registrada en la prueba FT_044_CHL_E5.0-E5.1?"
        )
        tiempos.append(time.perf_counter() - inicio)
    rapidas = sum(1 for t in tiempos if t < 8)
    return rapidas >= 9, f"{rapidas} de 10 en menos de 8 s"


CRITERIOS = [
    ("CA-01", "RF-01", "respuesta JSON con campos esperados", ca_01),
    ("CA-03", "RF-02", "cita explicita FT_044_CHL_E5.0-E5.1", ca_03),
    ("CA-04", "RF-03", "dato inexistente: no inventa cifras", ca_04),
    ("CA-07", "RNF-01", "9 de 10 consultas en menos de 8 s", ca_07),
]


def ejecutar(criterios):
    fallidos = 0
    for id_, cubre, descripcion, prueba in criterios:
        try:
            ok, evidencia = prueba()
        except Exception as error:
            ok = False
            evidencia = f"error: {type(error).__name__}({error})"
        estado = "PASA " if ok else "FALLA"
        print(f"{estado} {id_} ({cubre}) {descripcion} -> {evidencia}")
        fallidos += 0 if ok else 1
    cumplidos = len(criterios) - fallidos
    print(f"\n{cumplidos} de {len(criterios)} criterios cumplidos")


if __name__ == "__main__":
    ejecutar(CRITERIOS)
