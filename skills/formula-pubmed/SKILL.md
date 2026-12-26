---
name: formula-pubmed
description: Convierte los bloques conceptuales aprobados en estado.json en una fórmula de búsqueda válida para PubMed combinando términos MeSH y texto libre [tiab].
---

# formula-pubmed

## Tarea única

- Traducir los conceptos y términos aprobados en `estado.json` a una fórmula de búsqueda válida para **PubMed**.
- No define el tema ni los sinónimos; solo adapta la sintaxis para PubMed.

## Al iniciar

- Leer `estado.json` y tomar `conceptos` (bloques aprobados por el investigador).
- Si no hay conceptos aprobados, detenerse y volver a `skills/formula-busqueda/SKILL.md`.

## Reglas de sintaxis de PubMed

- Combinar vocabulario controlado `[MeSH]` (o `[MeSH Terms]`) con texto libre `[tiab]` (título y resumen).
- Se puede usar `[ti]` (solo título) o `[tw]` (texto libre + MeSH) si el investigador lo requiere.
- Escribir **siempre en MAYÚSCULAS** los operadores booleanos: `AND`, `OR`, `NOT`.
- Usar comillas dobles `"..."` para frases exactas.
- Usar truncamiento `*` solo al final de términos de texto libre.
- **No** usar truncamiento `*` con términos `[MeSH]`, porque desactiva el mapeo automático.
- Recordar que PubMed expande automáticamente los términos `[MeSH]` a sus términos más específicos.

## Pasos

- Para cada concepto, armar un bloque `(...)` que una con `OR` sus términos `[MeSH]` y sus términos `[tiab]`.
- Unir los bloques conceptuales con `AND`.
- Verificar que todos los booleanos estén en mayúsculas y que cada término tenga su etiqueta de campo.
- Mostrar la fórmula al investigador para su revisión y aprobación.
- Si el investigador pide ajustar amplitud o precisión, modificar solo lo solicitado.

## Al finalizar

- Guardar la fórmula aprobada en `formulas/pubmed.md` (incluir fecha y nota de filtros opcionales como años o idioma).
- Actualizar `estado.json` marcando `"pubmed"` como completada en las fórmulas generadas.
