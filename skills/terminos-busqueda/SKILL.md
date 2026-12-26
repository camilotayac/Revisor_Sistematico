---
name: terminos-busqueda
description: Analiza y propone variantes en inglés (sinónimos, siglas, frases y vocabulario controlado) usadas en títulos y resúmenes para cada concepto de una revisión sistemática.
---

# terminos-busqueda

## Tarea única

- Identificar y organizar todas las variantes de palabras en **inglés** que suelen aparecer en títulos y resúmenes de artículos para cada concepto aprobado en `estado.json`.
- No arma todavía las fórmulas finales de Scopus, Web of Science, PubMed ni Google Scholar.

## Al iniciar

- Leer `estado.json` y tomar `tema_investigacion` y `conceptos`.
- Si no hay conceptos definidos, detenerse y volver a `skills/formula-busqueda/SKILL.md`.
- Preguntar si el investigador tiene artículos semilla, títulos, resúmenes o una exportación piloto (CSV, RIS, BibTeX o texto) para analizar también.

## Qué analizar para cada concepto

- **Término principal** en inglés.
- **Sinónimos y frases equivalentes** (ej. `"magnetic field"`, `"static magnetic field"`).
- **Siglas y abreviaturas** frecuentes en títulos y resúmenes (ej. `SMF`, `EMF`).
- **Variantes morfológicas u ortográficas** (singular/plural, inglés británico/americano, guiones).
- **Términos controlados** si aplican (por ejemplo, MeSH para PubMed).
- Si el investigador entregó títulos o resúmenes semilla:
  - Extraer las palabras, frases y siglas reales que aparecen en esos textos.
  - Marcar cuáles vienen de los artículos semilla y cuáles son propuestas adicionales.

## Pasos

- Presentar las variantes en **inglés** agrupadas por concepto en listas sencillas (explicaciones al investigador en español).
- Señalar términos muy ambiguos (por ejemplo, siglas cortas que pueden tener otro significado en otra área) para que el investigador decida si conservarlos o usarlos con precaución.
- **Decisión del investigador:** pedir que apruebe, elimine o agregue términos por cada concepto antes de guardar.

## Al finalizar

- Guardar la lista aprobada en `terminos_busqueda.md` (separada por concepto y tipo de término).
- Actualizar `estado.json` con los términos en inglés aprobados dentro de `conceptos` y registrar la decisión en `decisiones`.
- Devolver el control a `skills/formula-busqueda/SKILL.md`.
