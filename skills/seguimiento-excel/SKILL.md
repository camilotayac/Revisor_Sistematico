---
name: seguimiento-excel
description: Crea y prepara el archivo Excel de seguimiento de una revisión sistemática a partir de templates/revision_template.xlsx, sin mezclar datos de otras revisiones.
---

# seguimiento-excel

## Tarea única

- Crear una copia limpia de `templates/revision_template.xlsx` para la revisión actual.
- No importa artículos ni marca duplicados; solo inicializa el archivo de seguimiento.

## Al iniciar

- Leer `estado.json` en la carpeta de trabajo del proyecto.
- Verificar si ya existe un archivo Excel de seguimiento definido en `estado.json` (campo `archivo_seguimiento`).
- Si **ya existe**: preguntar con opciones múltiples si se desea reutilizarlo o crear una copia nueva.
- Si **no existe**: copiar `templates/revision_template.xlsx` a la carpeta de trabajo (por defecto `revision_seguimiento.xlsx` o el nombre que elija el investigador).

## Hojas incluidas en la plantilla

- `Search` — Resumen PRISMA 2020 (registros por base, duplicados, excluidos, no recuperados, elegibilidad e incluidos).
- `Papers` — Tabla unificada de todos los registros importados.
- `Selected` — Cribado por título y resumen + estado de recuperación (`Recovery`).
- `Accepted_and_Recovered` — Artículos aceptados y recuperados.
- `Sesgo` — Evaluación de elegibilidad y riesgo de sesgo (columnas editables según el tema).
- `Reading` — Extracción de datos en lectura completa (columnas editables según el tema).
- Hojas crudas: `scopus`, `wos`, `pubmed`, `google_scholar`, `eric`, `ebsco`.

## Pasos

- Rellenar en `Search` el `tema_investigacion` y la fecha actual desde `estado.json`.
- Consultar `documentation/md/bmj.n71.full/bmj.n71.full.md` si el investigador quiere verificar las etapas PRISMA 2020.
- Preguntar al investigador (con opciones múltiples) si desea conservar las hojas estándar o ajustar las columnas de `Sesgo` y `Reading` desde ahora.

## Al finalizar

- Actualizar `estado.json` con:
  - `archivo_seguimiento`: ruta del Excel creado.
  - `fase_actual`: `"seguimiento-excel"` (o la siguiente que apruebe el investigador).
  - `paso_actual`: `"completado"`.
- Mostrar al investigador qué archivo se creó y ofrecer pasar a `unificar-bases`.
