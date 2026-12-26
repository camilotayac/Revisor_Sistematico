---
name: formula-scopus
description: Convierte los bloques conceptuales aprobados en estado.json en una fórmula de búsqueda válida para Scopus (TITLE-ABS-KEY, W/n, PRE/n, AND NOT).
---

# formula-scopus

## Tarea única

- Traducir los conceptos y términos aprobados en `estado.json` a una fórmula de búsqueda válida para **Scopus**.
- No define el tema ni los sinónimos; solo adapta la sintaxis para Scopus.

## Al iniciar

- Leer `estado.json` y tomar `conceptos` (bloques aprobados por el investigador).
- Si no hay conceptos aprobados, detenerse y volver a `skills/formula-busqueda/SKILL.md`.

## Reglas de sintaxis de Scopus

- Usar `TITLE-ABS(...)` como campo principal (solo título y resumen). Usar `TITLE-ABS-KEY(...)` únicamente si el investigador pide incluir palabras clave.
- **Importante (evitar 0 resultados):** la fórmula con `TITLE-ABS(...)` debe pegarse en **Advanced document search**, **no** en la caja básica de *Search documents* (esa caja envuelve automáticamente lo que se pega en `TITLE-ABS-KEY(TITLE-ABS(...))`).
- Si el investigador usa la caja básica, cambiar *Search within* a *Article title, Abstract* y pegar la expresión **sin** `TITLE-ABS(...)`.
- Usar operadores booleanos en mayúsculas: `AND`, `OR` y **`AND NOT`** (no usar `NOT` suelto).
- Usar comillas dobles `"..."` para frases exactas (no usar comillas simples).
- Usar `W/n` para proximidad sin orden fijo y `PRE/n` para orden fijo, solo cuando ayude a precisar el bloque.
- Usar `*` (0 o más caracteres) y `?` (1 carácter) para truncamiento/comodines.
- Evitar guiones o puntos pegados a `*` (por ejemplo, evitar `fire-*`).
- Recordar que Scopus no tiene vocabulario controlado tipo MeSH; depender de sinónimos y texto libre.

## Pasos

- Armar un bloque `(...)` por cada concepto uniendo sus términos con `OR`.
- Unir los bloques conceptuales con `AND`.
- Entregar la fórmula en una sola línea (sin saltos) para evitar errores al pegar, tanto con `TITLE-ABS(...)` (para *Advanced document search*) como sin el envoltorio (para la caja básica).
- Mostrar la fórmula al investigador para su revisión y aprobación.
- Si el investigador pide ajustar amplitud o precisión, modificar solo lo solicitado.

## Al finalizar

- Guardar la fórmula aprobada en `formulas/scopus.md` (incluir fecha y nota de filtros opcionales como años o idioma).
- Actualizar `estado.json` marcando `"scopus"` como completada en las fórmulas generadas.
