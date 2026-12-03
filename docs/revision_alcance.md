# Revisión del alcance
Revisor: Autorrevisión guiada con pauta de pares
Fecha: 2026-12-02

- Hallazgo 1 (criterio 2): RNF-01, RNF-03, RNF-04 y sus criterios dependían de endpoints marcados como Deseables (`/rag/query`, `/download`, `/health`) fuera del presupuesto de 28 h.
  Decisión: aceptado. Cambio: RNF-01, RNF-03, RNF-04 y sus criterios ahora se verifican exclusivamente sobre los endpoints imprescindibles (`POST /api/v1/chat` y `POST /api/v1/reports/generate`).

- Hallazgo 2 (criterio 4): CA-07, CA-09 y CA-11 mezclaban dos comprobaciones distintas en una sola frase, y CA-06 no nombraba un caso concreto de prueba.
  Decisión: aceptado. Cambio: se separaron las comprobaciones en criterios individuales (`CA-07` a `CA-13`, un criterio por comprobación) y se concretó `CA-06` con la prueba `FT_044_CHL_E5.0-E5.1` (a confirmar que será esta la prueba).

- Hallazgo 3 (criterio 5): El hito de contenedor (tecnología nueva del Módulo 3) quedaba al final de la construcción, después del generador `.docx`, aumentando el riesgo de integración tardía.
  Decisión: aceptado. Cambio: se adelantó el contenedor a `H3` (inmediatamente después de `H1` y `H2`), dejando WIs y `.docx` en `H4` y chequeos incrementales hacia `H5`.
