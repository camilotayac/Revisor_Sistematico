---
name: cribado-titulo-resumen
description: Apoya al investigador en el cribado por título y resumen de data/selected.csv usando criterios de inclusión y exclusión aprobados, proponiendo etiquetas y razones pero dejando siempre la decisión final al investigador.
---

# cribado-titulo-resumen

## Tarea única

- Evaluar título y resumen de los artículos en `data/selected.csv` frente a criterios de inclusión y exclusión aprobados por el investigador.
- No realiza lectura de texto completo, no evalúa riesgo de sesgo ni extrae datos finales.
- **Principio central:** la IA propone y justifica en una línea; el **investigador toma siempre la decisión final**.

## Al iniciar

- Leer `estado.json` y verificar que exista `data/selected.csv`.
- Si `data/selected.csv` no existe, volver a `skills/deduplicar-articulos/SKILL.md`.
- Verificar si `estado.json` ya tiene definidos `criterios_inclusion` y `criterios_exclusion`.
- Si **no están definidos**:
  - Detenerse y llamar a `skills/criterios-elegibilidad/SKILL.md` para definirlos y aprobarlos con el investigador.
- Verificar si `skills/calibracion-cribado/SKILL.md` ya se completó (`data/calibracion_tyr.csv` revisado y acuerdo aprobado).
- Si **no se ha calibrado todavía**:
  - Detenerse y llamar a `skills/calibracion-cribado/SKILL.md` para realizar la revisión a ciegas sobre la muestra aleatoria `n`.
- Consultar `documentation/md/bmj.n71.full/bmj.n71.full.md` si se requiere verificar el registro PRISMA 2020 de exclusiones.

## Pasos

- Trabajar en **lotes manejables** (ej. 10 a 25 artículos por turno) para facilitar la revisión humana.
- Para cada artículo pendiente (donde `Accepted based on title and abstract` está vacío):
  - Leer `Title` y `Abstract`.
  - Si falta `Abstract`, marcarlo como `"Sin resumen — revisar manualmente"`.
  - Proponer una recomendación: `Incluir`, `Excluir` o `Dudoso`.
  - Indicar en una sola frase qué criterio cumple o incumple (código corto de exclusión, ej. `E1: fuera de educación`, `E2: no usa rúbrica`, `E3: estudio secundario/revisión`).
- **Decisión del investigador (opciones múltiples):**
  - Aprobar las recomendaciones claras del lote.
  - Revisar uno por uno los casos marcados como `Dudoso` o en los que el investigador no esté de acuerdo.
- Escribir únicamente las decisiones aprobadas por el investigador en `data/selected.csv`:
  - `Accepted based on title and abstract`: `Yes` o `No`.
  - `Reason for rejection`: código/razón breve (solo si es `No`).
  - Dejar `Recovery` pendiente para la etapa de recuperación de texto completo.

## Al finalizar (o al pausar)

- Guardar `data/selected.csv` actualizado (UTF-8).
- Actualizar `estado.json` con:
  - `fase_actual`: `"cribado-titulo-resumen"`
  - `paso_actual`: progreso exacto (ej. `"lote-3-de-36"` o `"completado"`).
  - Conteo acumulado de `incluidos_tyr`, `excluidos_tyr`, `dudosos_tyr` y razones de exclusión.
- Al completar todos los artículos, ofrecer al investigador exportar el avance a Excel (`skills/exportar-excel/SKILL.md`).
