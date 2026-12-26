---
name: unificar-bases
description: Importa y estandariza las exportaciones crudas de cada base de datos (Scopus, WoS, PubMed, Google Scholar/PoP, ERIC, EBSCO) en data/papers.csv (UTF-8).
---

# unificar-bases

## Tarea única

- Estandarizar y unir los registros exportados de las distintas bases de datos en el archivo `data/papers.csv` (UTF-8).
- No elimina ni marca duplicados; eso lo hace `skills/deduplicar-articulos/SKILL.md`.
- No genera el `.xlsx`; eso lo hace `skills/exportar-excel/SKILL.md`.

## Al iniciar

- Leer `estado.json` en la carpeta de trabajo del proyecto.
- Verificar si existe la carpeta `csv/`; si **no existe**, crearla.
- Guardar en `csv/` los archivos CSV crudos de la búsqueda que suba el investigador (sin sobrescribir exportaciones anteriores).
- Identificar qué exportaciones crudas están disponibles dentro de `csv/` (o en formato RIS, BibTeX, XLSX o TXT si el investigador usó otro formato).
- Crear la carpeta `data/` si no existe.

## Metadatos recomendados al descargar los CSV

- **Mostrar esta lista al investigador antes de que descargue los archivos** (para evitar exportaciones incompletas o demasiado pesadas).
- **Esenciales:** `Title`, `Abstract`, `Authors`, `Year`, `DOI`, `PubMed ID` (si aplica) y `Language` / `Language of Original Document`.
- **Opcionales útiles:** `Source title`, `Document Type` y `Link` / URL.
- **No necesarios (para mantener el archivo liviano):** *References*, *Funding details* y *Affiliations* (salvo que se haga bibliometría).

## Columnas estándar de `data/papers.csv`

- `Duplicate` — dejar vacío o en `0` (se completa en `deduplicar-articulos`).
- `Duplicate Reason` — dejar vacío.
- `DOI` — normalizar en minúsculas y sin prefijo `https://doi.org/`.
- `PubMed ID` — conservar solo el número (sin texto extra).
- `Title` — título completo limpio.
- `Year` — año de publicación en formato numérico (4 dígitos).
- `Authors` — autores tal como vienen en la exportación.
- `Source` — nombre de la revista, libro o conferencia.
- `Document Type` — tipo de documento (artículo, revisión, conferencia, etc.).
- `Language of Original Document` — idioma original si la base lo reporta.
- `Abstract` — resumen completo si la exportación lo incluye.
- `Link` — URL del registro o artículo.
- `Database` — nombre consistente de la base (`Scopus`, `WoS`, `PubMed`, `Google Scholar`, `ERIC`, `EBSCO`).

## Pasos

- Ejecutar el script reutilizable `skills/unificar-bases/unificar.py` (Python estándar, sin dependencias externas):
  - `python3 skills/unificar-bases/unificar.py --input-dir csv --output data/papers.csv`
- El script mapea automáticamente `scopus.csv`, `wos.txt`, `pubmed.csv`/`.nbib`, `eric.nbib`, `google.csv` y CSV genéricos al formato estándar UTF-8.
- Guardar los conteos exactos de registros importados por cada base y la fecha de búsqueda en `estado.json`.
- Reportar cualquier campo faltante importante (por ejemplo, registros sin `DOI`, `Year`, `Abstract` o `Source`).
- **Decisión del investigador:** mostrar el resumen por base y pedir confirmación antes de pasar a `completar-metadatos`.

## Al finalizar

- Guardar `data/papers.csv`.
- Actualizar `estado.json` con `fase_actual`: `"unificar-bases"`, `paso_actual`: `"completado"` y el objeto `conteos_bases`.
- Sugerir continuar con `skills/completar-metadatos/SKILL.md`.
