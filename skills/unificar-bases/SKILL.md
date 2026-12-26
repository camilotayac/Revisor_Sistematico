---
name: unificar-bases
description: Importa y estandariza las exportaciones crudas de cada base de datos (Scopus, WoS, PubMed, Google Scholar/PoP, ERIC, EBSCO) dentro de la hoja Papers del Excel de seguimiento.
---

# unificar-bases

## Tarea única

- Estandarizar y unir los registros exportados de las distintas bases de datos en la hoja `Papers` del archivo de seguimiento.
- No elimina ni marca duplicados; eso lo hace `skills/deduplicar-articulos/SKILL.md`.

## Al iniciar

- Leer `estado.json` y ubicar `archivo_seguimiento`.
- Si no existe `archivo_seguimiento`, detenerse y llamar a `skills/seguimiento-excel/SKILL.md`.
- Identificar qué exportaciones crudas están disponibles (archivos CSV/RIS/XLSX/TXT o datos pegados en las hojas `scopus`, `wos`, `pubmed`, `google_scholar`, `eric`, `ebsco`).

## Mapeo estándar hacia la hoja `Papers`

- `Duplicate` — dejar vacío o en `0` (se completa en `deduplicar-articulos`).
- `Duplicate Reason` — dejar vacío.
- `DOI` — normalizar en minúsculas y sin prefijo `https://doi.org/`.
- `PubMed ID` — conservar solo el número (sin texto extra).
- `Title` — título completo limpio.
- `Year` — año de publicación en formato numérico (4 dígitos).
- `Authors` — autores tal como vienen en la exportación.
- `Language of Original Document` — idioma original si la base lo reporta.
- `Database` — nombre consistente de la base (`Scopus`, `WoS`, `PubMed`, `Google Scholar`, `ERIC`, `EBSCO`).

## Pasos

- Leer cada hoja o archivo crudo y mapear sus columnas al formato estándar de `Papers`.
- Registrar en la hoja `Search` el número exacto de registros importados por cada base y la fecha de búsqueda.
- Reportar cualquier campo faltante importante (por ejemplo, registros sin `DOI` ni `Year`).
- **Decisión del investigador:** mostrar el conteo por base y pedir confirmación antes de pasar a `deduplicar-articulos`.

## Al finalizar

- Guardar los cambios en el Excel de seguimiento.
- Actualizar `estado.json` con `fase_actual`: `"unificar-bases"`, `paso_actual`: `"completado"` y los conteos por base.
- Sugerir continuar con `skills/deduplicar-articulos/SKILL.md`.
