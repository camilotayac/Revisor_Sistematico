---
name: formula-ebsco
description: Convierte los bloques conceptuales aprobados en estado.json en una fórmula de búsqueda válida para EBSCOhost (Education Source, APA PsycINFO), usando TI, AB, SU y proximidad N#.
---

# formula-ebsco

## Tarea única

- Traducir los conceptos y términos aprobados en `estado.json` a una fórmula de búsqueda válida para **EBSCOhost** (ej. *Education Source*, *Education Full Text*, *APA PsycINFO*).
- No define el tema ni los sinónimos; solo adapta la sintaxis para EBSCOhost.

## Al iniciar

- Leer `estado.json` y tomar `conceptos` (bloques aprobados por el investigador).
- Si no hay conceptos aprobados, detenerse y volver a `skills/formula-busqueda/SKILL.md`.

## Reglas de sintaxis de EBSCOhost

- Usar `TI` (título), `AB` (resumen) y `SU` (términos de materia/subjects) o `DE` (descriptores exactos).
- Ejemplo de bloque: `(TI (...) OR AB (...) OR SU (...))`.
- Usar operadores booleanos en mayúsculas: `AND`, `OR`, `NOT`.
- Usar comillas dobles `"..."` para frases exactas.
- Usar truncamiento `*` (0 o más caracteres) y `?` (1 carácter) en texto libre.
- Usar `N#` (proximidad sin orden fijo, ej. `N3`) o `W#` (en orden fijo) cuando ayude a precisar un bloque.

## Pasos

- Armar un bloque `(...)` por cada concepto uniendo sus términos con `OR` en campos `TI`/`AB`/`SU`.
- Unir los bloques conceptuales con `AND`.
- Recordar al investigador verificar los términos de materia en el tesauro de la base EBSCO elegida (*Education Source* o *APA PsycINFO*).
- Mostrar la fórmula al investigador para su revisión y aprobación.

## Al finalizar

- Guardar la fórmula aprobada en `formulas/ebsco.md` (indicar fecha y base(s) de EBSCO seleccionadas).
- Actualizar `estado.json` marcando `"ebsco"` como completada en `formulas_generadas`.
