# Gate 2 — Integración, Observabilidad y Gobernanza (Servicio RAG)

Este documento detalla la configuración, verificación y ejecución del servicio RAG integrado para el Gate 2, incorporando persistencia vectorial, citación estricta de fuentes, filtros anti-inyección, observabilidad con trazas estructuradas (`trace_id`), supervisión humana interactiva (*Human-in-the-Loop*) y matriz de riesgos de gobernanza.

---

## 1. Requisitos Previos y Entorno

- **Python:** 3.10 o superior (recomendado 3.11 / 3.12).
- **Entorno virtual activo:** `.venv`

### Instalación de dependencias
Asegúrate de tener el entorno virtual activo y ejecutar:

```powershell
pip install -r requirements.txt
```

*(O de forma individual: `pip install langchain-core langchain-chroma langgraph python-dotenv`)*

### Configuración de Variables de Entorno (`.env`)
Configura tu clave en el archivo `.env` en la raíz del proyecto:
```env
GEMINI_API_KEY=tu_clave_de_gemini
```

---

## 2. Verificación Rápida del Entorno

Antes de correr el servicio, valida que todas las dependencias, la clave de API y el índice persistido estén listos:

```powershell
python verificar_entorno.py
```

**Salida esperada:**
```text
Python: 3.12.x
langchain-core: 1.6.x
langchain-chroma: 1.1.x
langgraph: 1.2.x
python-dotenv: 1.2.x
GEMINI_API_KEY: definida
indice en indice_gate2/: ok

Entorno listo para la corrida final
```

---

## 3. Ejecución del Servicio RAG Principal

El servicio principal reúne en un único pipeline:
- **Índice persistido:** Reutiliza `indice_gate2/` sin reconstruir embeddings en cada ejecución.
- **Filtro de inyección:** Sanitiza contexto sospechoso antes de inyectarlo al prompt.
- **Logging estructurado:** Emite eventos JSON con `trace_id` correlacionado y conteo de tokens sin exponer texto sensible.
- **Supervisión humana:** Demuestra el flujo de interrupción con `interrupt()` y reanudación con `Command(resume=True)`.

```powershell
python servicio_rag.py
```

---

## 4. Pruebas Automáticas y Criterios No-Compensables

Para validar automáticamente que se cumplen las cuatro condiciones obligatorias (pipeline sin excepciones, citación de fuentes, ausencia de datos crudos en logs y supervisión funcional):

```powershell
pytest test_gate2.py
```

**Resultado esperado:**
```text
test_gate2.py ....                                                       [100%]
4 passed in 0.xx s
```

---

## 5. Módulos Específicos de Gobernanza y Personalización

1. **Registro y diff de prompts (Paso 1):**
   ```powershell
   python registro_prompts.py
   ```
   *Genera huella SHA-256 de 12 caracteres y diff unificado entre versiones del prompt.*

2. **Grafo de supervisión humana (Paso 2):**
   ```powershell
   python grafo_supervision.py
   ```
   *Ejecuta los dos caminos: aprobación y rechazo de despliegue con LangGraph.*

3. **Matriz de riesgos (Paso 3):**
   ```powershell
   python matriz_riesgos.py
   ```
   *Evalúa los 5 riesgos específicos del proyecto de perforación en terreno y marca aquellos al límite.*

4. **Decisión de personalización:**
   *Consultar [docs/decision_personalizacion.md](docs/decision_personalizacion.md) para la justificación cuantitativa entre RAG, Fine-Tuning y PEFT (LoRA).*

5. **Registro del ensayo funcional:**
   *Consultar [docs/Registro_ensayo_gate2.md](docs/Registro_ensayo_gate2.md) para la bitácora de correcciones del pipeline.*
