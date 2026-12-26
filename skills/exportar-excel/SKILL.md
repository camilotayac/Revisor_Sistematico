---
name: exportar-excel
description: Exporta las tablas internas de trabajo (data/*.csv) y los conteos de estado.json al archivo Excel formateado basado en templates/revision_template.xlsx.
---

# exportar-excel

## Tarea única

- Convertir los archivos `data/*.csv` en un único archivo Excel (`.xlsx`) formateado usando `templates/revision_template.xlsx`.
- No importa exportaciones crudas, ni deduplica, ni modifica las decisiones del investigador.

## Al iniciar

- Leer `estado.json` para obtener `tema_investigacion`, conteos por base y `archivo_seguimiento` (por defecto `revision_seguimiento.xlsx`).
- Verificar qué archivos existen dentro de `data/` (`papers.csv`, `selected.csv`, `accepted_and_recovered.csv`, `sesgo.csv`, `reading.csv`).

## Pasos

- Copiar `templates/revision_template.xlsx` hacia la ruta de salida indicada por el investigador (o `revision_seguimiento.xlsx`).
- Cargar cada CSV (UTF-8) en su hoja correspondiente preservando encabezados y formato:
  - `data/papers.csv` → hoja `Papers`
  - `data/selected.csv` → hoja `Selected`
  - `data/accepted_and_recovered.csv` → hoja `Accepted_and_Recovered`
  - `data/sesgo.csv` → hoja `Sesgo`
  - `data/reading.csv` → hoja `Reading`
- Actualizar en la hoja `Search` el `tema_investigacion`, la fecha actual y los conteos por base desde `estado.json`.
- Verificar que las fórmulas PRISMA 2020 de la hoja `Search` queden intactas (sin errores ni wrappers incompatibles).
- Usar Python (`openpyxl`) para evitar problemas de separador regional (`,` vs `;`) al abrir en Excel.

## Al finalizar

- Guardar el archivo `.xlsx` generado.
- Actualizar `estado.json` con `archivo_seguimiento`, `fase_actual`: `"exportar-excel"` y `paso_actual`: `"completado"`.
- Mostrar al investigador la ruta del Excel generado y qué hojas fueron actualizadas.
