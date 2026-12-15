# Diario de fricción del caso modelo

Proyecto seguido: drillfield-ajeno (clon de DrillField API con un README mínimo de seis líneas).
Cada fila es un momento en que me detuve o tuve que adivinar.

| Nº | Qué pasó | Qué faltaba | Sección |
|----|----------|-------------|---------|
| 1 | La carpeta raíz tiene más de cuarenta entradas entre verificadores, matrices y carpetas del servicio, sin guía de cuál importa. | Qué hay en cada carpeta importante. | Estructura |
| 2 | El README solo decía "docker compose up". No supe si necesitaba Docker, qué versión de Python ni qué puertos debían estar libres. | Lo que hay que tener antes de empezar. | Requisitos |
| 3 | Con un entorno virtual nuevo e instalando requirements.txt, pytest dijo "No module named pytest". | Los pasos exactos de instalación para desarrollo. | Instalación |
| 4 | Instalé pytest a mano y falló por falta de httpx2. Hay dos archivos de requisitos y nada dice cuál usar. | Qué archivo instalar y para qué sirve cada uno. | Instalación |
| 5 | Sin Docker no supe cómo arrancar el servicio. Lo encontré leyendo la última línea del Dockerfile. | El comando para arrancar sin contenedor. | Cómo arrancar |
| 6 | "/salud" respondió "sin clave" y "modelo_activo": "simulado", y no supe si era un error. | Qué debe verse cuando todo va bien. | Cómo comprobar |
| 7 | El archivo ".env.example" estaba oculto y ninguna variable de entorno estaba explicada. | Cada variable, si es secreto y su valor por omisión. | Configuración |
| 8 | No supe qué cuerpo enviar a "/api/v1/chat": usé "pregunta" en lugar de "message" y dio 422. | Las operaciones y el cuerpo esperado de cada una. | Descripción |
| 9 | "/api/v1/pruebas/044" dio 422. El formato FT_000_ISO3_MODELO solo aparecía en el mensaje de error. | El formato del identificador de prueba. | Descripción |
| 10 | "Como manejo la presion laboral del equipo en turno?" respondió con la presión de FT_044 (310 PSI). No supe si era un error. | Lo que se sabe que no hace bien. | Limitaciones |
| 11 | Las respuestas salían de la muestra local en memoria y "/salud" decía "simulado". Nada lo explicaba. | Por qué el modelo y la recuperación son simulados. | Decisiones |
| 12 | Con el puerto 8000 ocupado, uvicorn dijo "address already in use". | Qué hacer cuando el puerto está ocupado. | Problemas frecuentes |
