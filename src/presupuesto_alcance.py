# Presupuesto de alcance - DrillField API (28 h totales, foco solo en imprescindibles)
# Tareas con tecnologia que nunca usaste cuestan mas de lo que parece
FACTOR_NOVEDAD = 1.5
# Horas totales disponibles (construccion + pruebas/docs/defensa + imprevistos)
HORAS_DISPONIBLES = 28
# Parte reservada para pruebas, documentacion y ensayo de la defensa
RESERVA_PRUEBAS_DOCS = 0.30
# Parte reservada para imprevistos
MARGEN_IMPREVISTOS = 0.20
CAPAS_OBLIGATORIAS = {"api", "rag", "contenedor"}

funcionalidades = [
    {"id": "RF-01", "horas": 2, "capa": "api",
     "nombre": "Endpoint POST /api/v1/chat con herramientas y metricas",
     "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-02", "horas": 2.5, "capa": "rag",
     "nombre": "Ingesta muestra local, indice y citas explicitas (FT_...)",
     "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-03", "horas": 1, "capa": "rag",
     "nombre": "Declarar ausencia de dato sin inventar valores",
     "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-04", "horas": 2, "capa": "rag",
     "nombre": "Busqueda directa con filtros en POST /api/v1/rag/query",
     "tipo": "deseable", "novedad": False, "sistema_real": False},
    {"id": "RF-05", "horas": 1.5, "capa": "otra",
     "nombre": "Orientacion de preparacion de prueba (WIs y parametros base)",
     "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-06", "horas": 2, "capa": "otra",
     "nombre": "Generacion de informe tecnico Word (.docx)",
     "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-07", "horas": 1, "capa": "api",
     "nombre": "Descarga HTTP del informe en GET /api/v1/reports/download",
     "tipo": "deseable", "novedad": False, "sistema_real": False},
    {"id": "RF-08", "horas": 1.5, "capa": "api",
     "nombre": "Verificacion de estado en GET /api/v1/health",
     "tipo": "deseable", "novedad": False, "sistema_real": False},
    {"id": "RF-09", "horas": 1, "capa": "api",
     "nombre": "Reinicio de sesion en POST /api/v1/chat/reset",
     "tipo": "deseable", "novedad": False, "sistema_real": False},
    {"id": "RNF-04", "horas": 2, "capa": "contenedor",
     "nombre": "Contenedor Docker que levanta el servicio con un comando",
     "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-10", "horas": 16, "capa": "otra",
     "nombre": "Interfaz web grafica corporativa",
     "tipo": "deseable", "novedad": True, "sistema_real": False},
    {"id": "RF-11", "horas": 12, "capa": "otra",
     "nombre": "Sincronizacion en vivo con red corporativa o ERP/CRM",
     "tipo": "deseable", "novedad": True, "sistema_real": True},
]


def horas_reales(f):
    return f["horas"] * (FACTOR_NOVEDAD if f["novedad"] else 1)


def presupuesto():
    neto = 1 - RESERVA_PRUEBAS_DOCS - MARGEN_IMPREVISTOS
    return round(HORAS_DISPONIBLES * neto, 2)


def recortar(lista):
    limite = presupuesto()
    usado = 0.0
    dentro, fuera = [], []
    orden = sorted(
        lista,
        key=lambda f: (f["tipo"] != "imprescindible", horas_reales(f)),
    )
    for f in orden:
        h = horas_reales(f)
        if f["sistema_real"]:
            fuera.append((f, "requiere datos o sistemas reales"))
        elif usado + h <= limite:
            dentro.append(f)
            usado += h
        else:
            fuera.append((f, "no cabe en el presupuesto"))
    return dentro, fuera, usado


def informe(lista):
    pedido = sum(horas_reales(f) for f in lista)
    dentro, fuera, usado = recortar(lista)
    print(
        f"Pedido: {pedido:.1f} h | Presupuesto: {presupuesto():.1f} h "
        f"({pedido / presupuesto():.1f} veces lo disponible)"
    )
    print(f"\nDENTRO DEL MVP ({usado:.1f} h):")
    for f in dentro:
        print(
            f"  {f['id']} {f['nombre']} [{f['capa']}, {horas_reales(f):.1f} h]"
        )
    print("\nFUERA DE ALCANCE:")
    for f, motivo in fuera:
        print(f"  {f['id']} {f['nombre']} -> {motivo}")
    faltantes = CAPAS_OBLIGATORIAS - {f["capa"] for f in dentro}
    if faltantes:
        print(
            "\nATENCION: capas obligatorias sin cubrir:",
            ", ".join(sorted(faltantes)),
        )
    else:
        print("\nLas tres capas obligatorias estan cubiertas.")


if __name__ == "__main__":
    informe(funcionalidades)
