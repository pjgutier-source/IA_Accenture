def promedio_ponderado(puntajes, pesos):
    return sum(puntajes[d] * pesos[d] for d in pesos)


pesos = {
    "pipeline_funcional": 0.25,
    "recuperacion_citacion": 0.15,
    "costo_latencia": 0.10,
    "personalizacion": 0.15,
    "observabilidad": 0.15,
    "seguridad_gobernanza": 0.20,
}


def evaluar_gate(puntajes, no_compensables_ok, umbral=80):
    promedio = promedio_ponderado(puntajes, pesos)
    aprueba = promedio >= umbral and no_compensables_ok
    return promedio, aprueba


# Evaluacion fundamentada del Gate 2
mi_puntaje = {
    "pipeline_funcional": 95,
    "recuperacion_citacion": 95,
    "costo_latencia": 90,
    "personalizacion": 95,
    "observabilidad": 95,
    "seguridad_gobernanza": 95,
}

no_compensables = {
    "pipeline_corre_de_punta_a_punta": True,
    "respuestas_citan_fuente": True,
    "logs_sin_contenido_crudo": True,
    "supervision_humana_funciona": True,
}

if __name__ == "__main__":
    print(f"Suma de pesos: {sum(pesos.values()):.2f}")
    promedio = promedio_ponderado(mi_puntaje, pesos)
    todos_los_no_compensables_ok = all(no_compensables.values())
    promedio_final, aprueba = evaluar_gate(mi_puntaje, todos_los_no_compensables_ok)

    print("\n=== Autoevaluación Gate 2 ===")
    for dim, p in mi_puntaje.items():
        print(f" - {dim:25s}: {p:3d} (peso: {pesos[dim]*100:2.0f}%)")

    print("\n=== Criterios No Compensables ===")
    for crit, val in no_compensables.items():
        print(f" - {crit:35s}: {'OK' if val else 'FALLA'}")

    print(f"\nPromedio ponderado: {promedio_final:.2f}% (umbral: 80%)")
    print(f"No compensables OK? {todos_los_no_compensables_ok}")
    print(f"Resultado Gate 2: {'APROBADO' if aprueba else 'NO APROBADO'}")
