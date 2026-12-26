---
name: seguimiento-excel
description: Inicializa la estructura de datos interna en CSV (data/) y prepara la referencia a la plantilla templates/revision_template.xlsx para exportar a Excel cuando el investigador lo necesite.
---

# seguimiento-excel

## Tarea única

- Inicializar la carpeta `data/` con los archivos CSV vacíos (UTF-8) y encabezados estándar para la revisión actual.
- No importa artículos, no marca duplicados ni exporta el `.xlsx`; para exportar se llama a `skills/exportar-excel/SKILL.md`.

## Al iniciar

- Leer `estado.json` en la carpeta de trabajo del proyecto.
- Verificar si ya existe la carpeta `data/` con archivos CSV de esta revisión.
- Si **ya existen**: preguntar con opciones múltiples si se desean reutilizar o reiniciar.
- Si **no existen**: crear `data/` y los archivos CSV base con encabezados estándar.

## Archivos CSV creados en `data/`

- `data/papers.csv` — Tabla unificada de registros importados.
- `data/selected.csv` — Cribado por título y resumen + estado de recuperación (`Recovery`).
- `data/accepted_and_recovered.csv` — Artículos aceptados y recuperados.
- `data/sesgo.csv` — Evaluación de elegibilidad y riesgo de sesgo (columnas editables según el tema).
- `data/reading.csv` — Extracción de datos en lectura completa (columnas editables según el tema).

## Pasos

- Consultar `documentation/md/bmj.n71.full/bmj.n71.full.md` si el investigador desea verificar las etapas PRISMA 2020.
- Preguntar al investigador (con opciones múltiples) si desea conservar las columnas estándar o ajustar las columnas de `data/sesgo.csv` y `data/reading.csv` desde ahora.
- Recordar que en cualquier momento se puede generar el Excel formateado llamando a `skills/exportar-excel/SKILL.md` (basado en `templates/revision_template.xlsx`).

## Al finalizar

- Actualizar `estado.json` con `carpeta_datos`: `"data/"`, `fase_actual`: `"seguimiento-excel"` y `paso_actual`: `"completado"`.
- Mostrar al investigador qué archivos se crearon y ofrecer pasar a `unificar-bases`.
