---
name: formula-busqueda
description: Define el tema, los conceptos clave, sinónimos y bases de datos para una revisión sistemática, y llama a la skill específica de cada base elegida para generar su fórmula de búsqueda.
---

# formula-busqueda

## Tarea única

- Preparar y aprobar los bloques conceptuales de búsqueda con el investigador.
- Llamar a la skill correspondiente de cada base de datos elegida para generar su fórmula.
- No redacta directamente la sintaxis específica de cada base; eso lo hace cada sub-skill.

## Al iniciar

- Buscar y leer `estado.json` en la carpeta de trabajo del proyecto.
- Si `estado.json` **no existe**:
  - Preguntar al investigador qué desea investigar.
  - Crear `estado.json` desde cero con los campos base (`tema_investigacion`, `fase_actual`, `paso_actual`, `marco`, `conceptos`, `bases_datos`, `formulas_generadas`, `decisiones`, `pendientes`).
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
- **Decisión del investigador:** pedir que apruebe, elimine o agregue términos antes de generar cualquier fórmula.
- Preguntar en qué bases de datos se va a buscar y guardar la selección en `estado.json`.
- Llamar únicamente a las sub-skills de las bases elegidas:
  - `"scopus"` → `skills/formula-scopus/SKILL.md`
  - `"wos"` → `skills/formula-wos/SKILL.md`
  - `"pubmed"` → `skills/formula-pubmed/SKILL.md`
  - `"google-scholar"` → `skills/formula-google-scholar/SKILL.md`

## Al finalizar (o al pausar)

- Actualizar `estado.json` con:
  - `fase_actual`: `"formula-busqueda"`
  - `paso_actual`: el paso exacto donde se quedó (o `"completado"` cuando todas las bases elegidas estén aprobadas)
  - `formulas_generadas`: lista de bases ya completadas.
  - Las decisiones tomadas por el investigador.
  - Los elementos pendientes.
- Mostrar al investigador qué archivos se guardaron en `formulas/` y dónde.

## Ejemplo mínimo de `estado.json`

```json
{
  "tema_investigacion": "",
  "fase_actual": "formula-busqueda",
  "paso_actual": "definir-tema",
  "marco": "",
  "conceptos": [],
  "bases_datos": [],
  "formulas_generadas": [],
  "decisiones": [],
  "pendientes": [
    "Definir qué se quiere investigar",
    "Elegir marco y conceptos clave",
    "Aprobar sinónimos y términos controlados",
    "Elegir bases de datos",
    "Generar y aprobar fórmulas por base de datos"
  ]
}
```
