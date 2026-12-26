---
name: deduplicar-articulos
description: Detecta y marca registros duplicados en data/papers.csv usando DOI, PubMed ID y título normalizado, y genera data/selected.csv con los registros únicos.
---

# deduplicar-articulos

## Tarea única

- Identificar y marcar duplicados en `data/papers.csv`, sin borrar ninguna fila original.
- Generar `data/selected.csv` con los registros únicos (`Duplicate = 0`) para iniciar el cribado.

## Al iniciar

- Leer `estado.json`.
- Verificar que exista `data/papers.csv` con registros unificados; si falta, volver a `skills/unificar-bases/SKILL.md`.
- Se recomienda haber ejecutado `skills/completar-metadatos/SKILL.md` previamente para detectar duplicados con mayor precisión.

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

- Ejecutar el script reutilizable `skills/deduplicar-articulos/deduplicar.py` (Python estándar, sin dependencias externas):
  - `python3 skills/deduplicar-articulos/deduplicar.py --papers data/papers.csv --selected data/selected.csv`
  - Usar `--dry-run` si se desea revisar conteos antes de escribir archivos.
- El script preserva todas las filas originales en `data/papers.csv`.
- Mostrar al investigador un resumen de:
  - Total de registros en `data/papers.csv`.
  - Duplicados detectados por `DOI`, `PMID` y `Title`.
  - Casos dudosos que requieren decisión humana.
- **Decisión del investigador:** resolver con opciones múltiples los casos dudosos (si existen) y aprobar el conteo final.
- Verificar que `data/selected.csv` contenga solo las filas donde `Duplicate = 0`, con `#`, `Accepted based on title and abstract`, `Recovery` y `Reason for rejection`.
- Verificar coherencia de los conteos con PRISMA 2020 (`documentation/md/bmj.n71.full/bmj.n71.full.md`).

## Al finalizar

- Guardar `data/papers.csv` actualizado y `data/selected.csv`.
- Actualizar `estado.json` con `fase_actual`: `"deduplicar-articulos"`, `paso_actual`: `"completado"` y el conteo de duplicados y únicos.
- Ofrecer al investigador continuar con el cribado o exportar a Excel (`skills/exportar-excel/SKILL.md`).
