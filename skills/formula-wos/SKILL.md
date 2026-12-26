---
name: formula-wos
description: Convierte los bloques conceptuales aprobados en estado.json en una fórmula de búsqueda válida para Web of Science Core Collection (TS=, NEAR/x, comodines).
---

# formula-wos

## Tarea única

- Traducir los conceptos y términos aprobados en `estado.json` a una fórmula de búsqueda válida para **Web of Science (Core Collection)**.
- No define el tema ni los sinónimos; solo adapta la sintaxis para Web of Science.

## Al iniciar

- Leer `estado.json` y tomar `conceptos` (bloques aprobados por el investigador).
- Si no hay conceptos aprobados, detenerse y volver a `skills/formula-busqueda/SKILL.md`.

## Reglas de sintaxis de Web of Science

- Usar `TS=` (*Topic*: título, resumen, keywords de autor y Keywords Plus) como campo principal.
- También se pueden usar `TI=`, `AB=` o `AK=` si el investigador pide restringir un campo.
- Usar operadores booleanos en mayúsculas: `AND`, `OR` y `NOT`.
- Usar `NEAR/x` para proximidad (cualquier orden), siempre con paréntesis claros porque `NEAR` tiene prioridad sobre `OR`.
- Usar comillas dobles `"..."` para frases exactas (las palabras sueltas sin comillas se lematizan solas).
- Usar comodines con cuidado: `*` (0 o más caracteres, dejando al menos 3 caracteres antes del `*`), `?` (1 carácter) y `$` (0 o 1 carácter).
- Recomendar ejecutar siempre en **Web of Science Core Collection** (no en *All Databases*).

## Pasos

- Armar un bloque `TS=(...)` por cada concepto uniendo sus términos con `OR`.
- Unir los bloques conceptuales con `AND`.
- Revisar que ningún bloque tenga demasiados operadores innecesarios.
- Mostrar la fórmula al investigador para su revisión y aprobación.
- Si el investigador pide ajustar amplitud o precisión, modificar solo lo solicitado.

## Al finalizar

- Guardar la fórmula aprobada en `formulas/wos.md` (incluir fecha, indicación de usar *Core Collection* y filtros opcionales).
- Actualizar `estado.json` marcando `"wos"` como completada en las fórmulas generadas.
