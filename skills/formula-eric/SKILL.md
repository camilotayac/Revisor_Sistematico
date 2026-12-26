---
name: formula-eric
description: Convierte los bloques conceptuales aprobados en estado.json en una fórmula de búsqueda válida para ERIC (educación), combinando descriptores DE y texto libre.
---

# formula-eric

## Tarea única

- Traducir los conceptos y términos aprobados en `estado.json` a una fórmula de búsqueda válida para **ERIC** (*Education Resources Information Center*).
- No define el tema ni los sinónimos; solo adapta la sintaxis para ERIC.

## Al iniciar

- Leer `estado.json` y tomar `conceptos` (bloques aprobados por el investigador).
- Si no hay conceptos aprobados, detenerse y volver a `skills/formula-busqueda/SKILL.md`.

## Reglas de sintaxis de ERIC

- Combinar descriptores del tesauro de ERIC (`DE "..."` o `descriptor:"..."` según la interfaz) con texto libre en título y resumen.
- En la interfaz **EBSCOhost** de ERIC usar: `TI (...) OR AB (...) OR DE "..."`.
- En la interfaz web gratuita **eric.ed.gov** usar: `title:(...) OR abstract:(...) OR descriptor:"..."`.
- Usar operadores booleanos en mayúsculas: `AND`, `OR`, `NOT`.
- Usar comillas dobles `"..."` para frases exactas.
- Usar `*` para truncamiento al final de palabras de texto libre (no truncar descriptores exactos).

## Pasos

- Armar un bloque `(...)` por cada concepto uniendo sus términos con `OR`.
- Unir los bloques conceptuales con `AND`.
- Incluir nota recordando verificar los descriptores en el tesauro oficial de ERIC (`eric.ed.gov/?ti=`).
- Mostrar la fórmula al investigador para su revisión y aprobación.

## Al finalizar

- Guardar la fórmula aprobada en `formulas/eric.md` (incluir versión para `eric.ed.gov` y, si aplica, nota para EBSCOhost).
- Actualizar `estado.json` marcando `"eric"` como completada en `formulas_generadas`.
