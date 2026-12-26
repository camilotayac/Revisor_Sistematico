---
name: traduccion-cientifica
description: Traduce títulos y resúmenes académicos de forma técnica, científica, concreta y fiel al texto original (inglés a español), sin inventar, omitir ni alucinar información.
---

# traduccion-cientifica

## Tarea única

- Traducir de manera **técnica, científica y concreta** títulos y resúmenes académicos para que el investigador pueda leerlos en su idioma preferido (por defecto, de inglés a español).
- No evalúa elegibilidad, no resume interpretando ni decide inclusión/exclusión; solo traduce con fidelidad estricta.

## Reglas de fidelidad (obligatorias)

- **No inventar ni alucinar:** no agregar conclusiones, causas, poblaciones ni detalles que no estén explícitos en el texto original.
- **No omitir datos clave:** conservar cifras, tamaños de muestra (`n`), duraciones, nombres de instrumentos, pruebas estadísticas y grupos control/experimental.
- **Precisión terminológica:** usar equivalentes científicos exactos (ej. *self-regulated learning* → *aprendizaje autorregulado*, *control group* → *grupo control*, *inter-rater reliability* → *confiabilidad entre evaluadores*).
- **Si un término es muy específico o ambiguo:** mantener el término original entre paréntesis la primera vez, ej. *aprendizaje del inglés como lengua extranjera (EFL)*.
- **No sobrescribir el original:** conservar intactos `Title` y `Abstract` originales en los CSV (`data/selected.csv`, `data/calibracion_tyr.csv`).

## Pasos

- Recibir el `Title` y `Abstract` originales en inglés.
- Traducir título y resumen de forma directa y concreta al español científico.
- Revisar rápidamente que todas las cifras y términos clave coincidan exactamente con el original.
- Entregar la traducción al investigador (y a la skill que la llamó, ej. `calibracion-cribado`).
