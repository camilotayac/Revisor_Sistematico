---
name: formula-google-scholar
description: Convierte los bloques conceptuales aprobados en estado.json en una consulta corta y válida para Google Scholar, documentando sus límites para PRISMA.
---

# formula-google-scholar

## Tarea única

- Traducir los conceptos y términos aprobados en `estado.json` a una o más consultas cortas válidas para **Google Scholar** (Google Académico).
- No define el tema ni los sinónimos; solo adapta la sintaxis para Google Scholar.

## Al iniciar

- Leer `estado.json` y tomar `conceptos` (bloques aprobados por el investigador).
- Si no hay conceptos aprobados, detenerse y volver a `skills/formula-busqueda/SKILL.md`.

## Reglas de sintaxis de Google Scholar

- Recordar que Google Scholar busca en **texto completo** por defecto (no existe equivalente a `TITLE-ABS-KEY`).
- Usar `intitle:` si el investigador desea restringir la búsqueda al título.
- Usar comillas dobles `"..."` para frases exactas.
- Usar `OR` en mayúsculas, espacio como `AND` y `-` para excluir términos.
- **No** usar truncamiento `*` ni anidaciones complejas.
- Mantener consultas cortas y simples (priorizar los términos más representativos de cada concepto).

## Limitaciones para PRISMA

- Google Scholar muestra solo los primeros **1.000 resultados**.
- El orden de resultados puede variar según fecha, ubicación e idioma.
- Usar principalmente como búsqueda **complementaria o de literatura gris**.
- Documentar fecha exacta de búsqueda y cuántos resultados se revisaron.

## Pasos

- Seleccionar los términos principales de cada concepto (sin saturar la longitud de la consulta).
- Armar una consulta base simple (y una alternativa con `intitle:` si aporta precisión).
- Mostrar la(s) consulta(s) y sus límites al investigador para su revisión y aprobación.

## Al finalizar

- Guardar la(s) consulta(s) aprobada(s) en `formulas/google_scholar.md` (incluir fecha, advertencia de límite de 1.000 resultados y espacio para registrar cuántos se revisarán).
- Actualizar `estado.json` marcando `"google-scholar"` como completada en las fórmulas generadas.
