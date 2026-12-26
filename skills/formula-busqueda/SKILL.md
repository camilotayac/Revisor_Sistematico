---
name: formula-busqueda
description: Construye y refina la fórmula de búsqueda booleana para una revisión sistemática. Lee estado.json para continuar donde quedó o iniciar desde cero, proponiendo términos y dejando las decisiones al investigador.
---

# formula-busqueda

## Tarea única

- Construir y refinar la fórmula de búsqueda para una revisión sistemática de literatura.
- No realiza cribado, ni descarga artículos, ni extrae datos.

## Al iniciar

- Buscar y leer el archivo `estado.json` en la carpeta de trabajo del proyecto.
- Si `estado.json` **no existe**:
  - Preguntar al investigador qué desea investigar.
  - Crear `estado.json` desde cero con los campos base (`tema_investigacion`, `fase_actual`, `paso_actual`, `marco`, `conceptos`, `bases_datos`, `decisiones`, `pendientes`).
- Si `estado.json` **existe**:
  - Mostrar un resumen breve de qué se está investigando y en qué paso va.
  - Preguntar si se continúa desde ese punto o si se desea modificar algo.

## Pasos

- Descomponer el tema en conceptos clave (sugerir un marco como PICO, PCC u otro según el tipo de revisión).
- Esperar confirmación del investigador sobre el marco y los conceptos.
- Para cada concepto, proponer:
  - Términos principales.
  - Sinónimos y variantes en inglés y español.
  - Términos controlados si aplican (MeSH, DeCS, Emtree, IEEE, etc.).
- **Decisión del investigador:** pedir que apruebe, elimine o agregue términos antes de construir la fórmula.
- Preguntar en qué bases de datos se va a buscar (ej. Scopus, Web of Science, PubMed, IEEE Xplore, etc.).
- Construir la cadena de búsqueda usando operadores booleanos (`AND`, `OR`, `NOT`), comillas, paréntesis y truncamientos.
- Adaptar la sintaxis de la fórmula a cada base de datos elegida.
- Revisar con el investigador si la fórmula es demasiado amplia o demasiado estrecha, y ajustar si hace falta.

## Al finalizar (o al pausar)

- Actualizar `estado.json` con:
  - `fase_actual`: `"formula-busqueda"`
  - `paso_actual`: el paso exacto donde se quedó (o `"completado"`)
  - Las decisiones tomadas por el investigador.
  - Los elementos pendientes.
- Guardar la versión aprobada de la fórmula en su propio archivo `formula_busqueda.md`.
- Mostrar al investigador qué se guardó y dónde.

## Ejemplo mínimo de `estado.json`

```json
{
  "tema_investigacion": "",
  "fase_actual": "formula-busqueda",
  "paso_actual": "definir-tema",
  "marco": "",
  "conceptos": [],
  "bases_datos": [],
  "decisiones": [],
  "pendientes": [
    "Definir qué se quiere investigar",
    "Elegir marco y conceptos clave",
    "Aprobar sinónimos y términos controlados",
    "Elegir bases de datos",
    "Aprobar fórmula de búsqueda"
  ]
}
```
