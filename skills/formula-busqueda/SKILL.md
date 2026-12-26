---
name: formula-busqueda
description: Coordina la construcción de la estrategia de búsqueda en inglés: define tema, marco y conceptos en estado.json, llama a terminos-busqueda y luego a la skill de cada base de datos elegida.
---

# formula-busqueda

## Tarea única

- Coordinar el bloque de fórmula de búsqueda: definir tema, marco, conceptos y bases de datos en `estado.json`.
- No expande los sinónimos ni redacta la sintaxis de cada base; delega cada tarea a su propia sub-skill.
- Las instrucciones y la conversación son en **español**; los **términos y fórmulas de búsqueda** se trabajan en **inglés**.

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
- Llamar a `skills/terminos-busqueda/SKILL.md` para analizar y aprobar las variantes, siglas y sinónimos en **inglés** de cada concepto.
- Preguntar en qué bases de datos se va a buscar y guardar la selección en `estado.json`.
- Llamar únicamente a las sub-skills de las bases elegidas:
  - `"scopus"` → `skills/formula-scopus/SKILL.md`
  - `"wos"` → `skills/formula-wos/SKILL.md`
  - `"pubmed"` → `skills/formula-pubmed/SKILL.md`
  - `"google-scholar"` → `skills/formula-google-scholar/SKILL.md`
  - `"eric"` → `skills/formula-eric/SKILL.md`
  - `"ebsco"` → `skills/formula-ebsco/SKILL.md`
- Tras la búsqueda piloto en una base principal (ej. Scopus): si el número de resultados es demasiado alto o bajo, llamar a `skills/refinar-busqueda/SKILL.md` con una muestra piloto (~100 artículos) y el total encontrado.

## Al finalizar (o al pausar)

- Actualizar `estado.json` con:
  - `fase_actual`: `"formula-busqueda"`
  - `paso_actual`: el paso exacto donde se quedó (o `"completado"` cuando todas las bases elegidas estén aprobadas)
  - `formulas_generadas`: lista de bases ya completadas.
  - Las decisiones tomadas por el investigador.
  - Los elementos pendientes.
- Mostrar al investigador qué archivos se guardaron en `terminos_busqueda.md` y `formulas/`.

## Ejemplo mínimo de `estado.json`

```json
{
  "tema_investigacion": "",
  "idioma_busqueda": "en",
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
    "Aprobar términos y siglas en inglés (terminos-busqueda)",
    "Elegir bases de datos",
    "Generar y aprobar fórmulas por base de datos"
  ]
}
```
