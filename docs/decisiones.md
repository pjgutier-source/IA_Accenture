# Decisiones de arquitectura — DrillField API

Cada decisión dice qué se decidió, por qué, qué se descartó y qué
cuesta. El README las resume; aquí está el detalle.

## D-01 Recuperación por palabras clave sobre muestra local, sin embeddings

- **Estado:** vigente
- **Contexto:** La muestra local no confidencial tiene documentos
  acotados (`FT_044_CHL_E5.0-E5.1` y el manual DTH) y el servicio debe
  dar resultados repetibles, sin red ni claves, para poder probarlo.
- **Decisión:** Se recuperan los fragmentos que contienen palabras
  clave, comparadas sin tildes ni mayúsculas, en la consulta técnica.
- **Alternativas descartadas:** Búsqueda por embeddings sobre ChromaDB:
  exige modelo de embeddings y dependencias externas que las pruebas en
  frío no deben necesitar. Búsqueda de texto completo: sigue sin
  entender el sentido y agrega una dependencia adicional.
- **Costo:** No distingue el sentido ni reconoce sinónimos ni consultas
  en otros idiomas. Lo declaran LIM-01 y LIM-02.

## D-02 Modelo simulado por omisión, y falla a la vista

- **Estado:** vigente
- **Contexto:** Las pruebas y las demostraciones no pueden depender de
  un servicio externo, y un modelo no disponible no debe contestar con
  otro sin avisar.
- **Decisión:** MODELO vale simulado por omisión. Con MODELO=real y sin
  modelo disponible, el servicio responde 503. El respaldo solo actúa
  si PERMITIR_RESPALDO=1, y /salud dice cuál atiende.
- **Alternativas descartadas:** Caer siempre al simulado: oculta fallos
  y entrega respuestas que nadie pidió. Exigir siempre el modelo real:
  impide ejecutar el proyecto sin clave ni red.
- **Costo:** Quien pide el modelo real y no lo tiene recibe un error 503
  en vez de una respuesta, y el cliente real de Gemini aún no está
  integrado (docs/respaldos.md).

## D-03 Un contrato en cada borde y errores uniformes

- **Estado:** vigente
- **Contexto:** La entrada del usuario no es de fiar y los componentes
  de la cadena deben fallar de forma diagnosticable y consistente.
- **Decisión:** Pydantic valida la consulta, los identificadores de
  prueba (`FT_000_ISO3_MODELO`) y los datos de informes; cada componente
  valida su frontera y todos los errores devuelven codigo, mensaje y
  campos sin repetir la entrada enviada.
- **Alternativas descartadas:** Validar solo en la ruta HTTP: un
  componente defectuoso pasaría datos malos al siguiente. Mensajes de
  error libres por ruta: cada endpoint fallaría distinto y los clientes
  no podrían depender del formato.
- **Costo:** Más código de validación en cada componente, y mensajes de
  Pydantic en inglés, como se ve en el ejemplo E-04 de docs/api.md.

## D-04 Defensa en capas contra inyección, fugas y alucinaciones

- **Estado:** vigente
- **Contexto:** Un filtro único se evade, y una instrucción en el
  prompt no obliga a un modelo a ser fiel a la muestra documental.
- **Decisión:** Un filtro revisa la entrada y los fragmentos
  recuperados, la salida oculta secretos e instrucciones internas y
  servicio/fundamentacion.py descarta respuestas con cifras o fuentes no
  respaldadas. Los registros guardan longitud y conteos, nunca el texto
  de la consulta.
- **Alternativas descartadas:** Solo instrucciones en el prompt: el
  modelo puede ignorarlas. Solo un filtro de entrada: una orden
  escondida en un fragmento documental lo atraviesa.
- **Costo:** Las reglas leen palabras y no ven una orden disfrazada con
  guiones ni una afirmación sutil o cifra en letras. Lo declaran LIM-03,
  LIM-04 y LIM-05, con revisión manual semanal.

## D-05 Dos contenedores desacoplados: API e interfaz

- **Estado:** vigente
- **Contexto:** La interfaz web es una pieza de demostración y no debe
  tener acceso al modelo ni a la clave GEMINI_API_KEY.
- **Decisión:** api e interfaz son dos servicios separados en
  compose.yaml. La interfaz solo llama a la API por la red interna de
  Compose.
- **Alternativas descartadas:** Una sola imagen con ambos servicios: la
  interfaz heredaría el acceso a la clave y a la lógica. Una página
  estática servida desde la API: no ejercita la comunicación entre
  contenedores.
- **Costo:** Dos imágenes Docker que construir y mantener, y un arranque
  en Compose que debe esperar el healthcheck de la API.

## D-06 La documentación de la API se genera y se comprueba

- **Estado:** vigente
- **Contexto:** Una referencia de endpoints escrita a mano se
  desactualiza cada vez que cambia el servicio sin que nadie lo note.
- **Decisión:** docs/api.md se genera ejecutando ejemplos reales contra
  la aplicación en memoria, y python generar_api_md.py --comprobar
  falla si el archivo quedó desactualizado.
- **Alternativas descartadas:** Escribir la referencia a mano en
  Markdown. Depender solo de /docs de FastAPI: no muestra ejemplos de
  error, tablas de catálogo ni equivalentes para Windows PowerShell.
- **Costo:** Cada operación nueva exige al menos un ejemplo en
  ejemplos_api.py, y las tablas que no están en OpenAPI (como los campos
  de /salud) se mantienen explícitamente en el generador.
