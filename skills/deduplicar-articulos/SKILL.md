---
name: deduplicar-articulos
description: Detecta y marca registros duplicados en la hoja Papers usando DOI, PubMed ID y título normalizado, y prepara la hoja Selected con los registros únicos.
---

# deduplicar-articulos

## Tarea única

- Identificar y marcar duplicados en la hoja `Papers`, sin borrar ninguna fila original.
- Copiar los registros únicos (`Duplicate = 0`) a la hoja `Selected` para iniciar el cribado.

## Al iniciar

- Leer `estado.json` y ubicar `archivo_seguimiento`.
- Verificar que la hoja `Papers` tenga registros unificados; si está vacía, volver a `skills/unificar-bases/SKILL.md`.

## Reglas de detección (en orden)

- **1. DOI exacto** (en minúsculas, sin espacios ni prefijo `https://doi.org/`):
  - Si coincide con una fila anterior → `Duplicate = 1`, `Duplicate Reason = "DOI"`.
- **2. PubMed ID exacto** (si no hubo coincidencia por DOI):
  - Si coincide con una fila anterior → `Duplicate = 1`, `Duplicate Reason = "PMID"`.
- **3. Título normalizado** (minúsculas, sin signos de puntuación ni espacios dobles):
  - Si coincide con una fila anterior (idealmente mismo `Year` o diferencia ≤ 1 año) → `Duplicate = 1`, `Duplicate Reason = "Title"`.
- **4. Casos dudosos** (títulos muy parecidos pero no idénticos):
  - **No marcar automáticamente.** Listarlos para decisión del investigador.

## Pasos

- Ejecutar la revisión sobre `Papers` preservando todas las filas originales.
- Mostrar al investigador un resumen de:
  - Total de registros en `Papers`.
  - Duplicados detectados por `DOI`, `PMID` y `Title`.
  - Casos dudosos que requieren decisión humana.
- **Decisión del investigador:** resolver con opciones múltiples los casos dudosos (si existen) y aprobar el conteo final.
- Copiar a la hoja `Selected` las filas con `Duplicate = 0` numerando la columna `#`.
- Verificar que la hoja `Search` refleje automáticamente los totales y duplicados (según PRISMA 2020 en `documentation/md/bmj.n71.full/bmj.n71.full.md`).

## Al finalizar

- Guardar el Excel de seguimiento actualizado.
- Actualizar `estado.json` con `fase_actual`: `"deduplicar-articulos"`, `paso_actual`: `"completado"` y el conteo de duplicados y únicos.
- Ofrecer al investigador continuar con el cribado por título y resumen.
