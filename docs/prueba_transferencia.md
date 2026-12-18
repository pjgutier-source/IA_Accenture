# Prueba de transferencia

Fecha: 2026-12-17
Lector: Auto-revision en frio (sin ayuda de notas internas), en Windows 11
Meta: llegar a la primera respuesta en 30 minutos o menos y sin preguntas.
Huella del registro: dd13486e451a

## Pasadas

| Pasada | Minutos | Preguntas al autor | Resultado |
|--------|---------|--------------------|-----------|
| 1 | 34 | 2 | no cumple |
| 2 | 19 | 0 | cumple |

## Observaciones

| ID | Pasada | Momento | Que paso | Causa | Arreglo | Estado |
|----|--------|---------|----------|-------|---------|--------|
| T-01 | 1 | usar la API | Probo /api/v1/pruebas/FT_045_CHL_E5.1 y recibio 404. No sabia que pruebas existen en la muestra local. | documentacion | Tabla de pruebas catalogadas en docs/api.md y una frase en el README. | resuelta |
| T-02 | 1 | usar la API | No entendio la diferencia entre modelo y modelo_activo en /salud. | documentacion | Tabla con el significado de los campos de /salud en docs/api.md. | resuelta |
| T-03 | 1 | usar la API | En PowerShell, curl no acepto el cuerpo JSON. | entorno | Un ejemplo en Python, de una linea, junto a cada curl en docs/api.md y nota en el README. | resuelta |
| T-04 | 1 | probar un error | Arranco con MODELO=real, recibio 503 y no hallo ese estado en docs/api.md. | documentacion | El 503 se declara en /salud y /api/v1/chat, con los ejemplos E-10 y E-11. | resuelta |
| T-05 | 1 | hacer preguntas | Pregunto "penetration rate" en ingles y el servicio no encontro respuesta. | producto | Se declara como limitacion: solo reconoce palabras clave en espanol. | declarada |
| T-06 | 1 | hacer preguntas | Pregunto "Cual fue el rendimiento del martillo?" y no hubo respuesta: "rendimiento" no es palabra clave. | producto | Es la misma limitacion: no entiende sinonimos. | declarada |
