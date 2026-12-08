import criterios_demo as cd


def consultar_roto(pregunta, session_id="test-01"):
    return {"session_id": session_id}


cd.consultar = consultar_roto
cd.ejecutar(cd.CRITERIOS)
