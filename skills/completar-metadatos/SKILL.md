---
name: completar-metadatos
description: Completa metadatos faltantes en data/papers.csv (DOI, PubMed ID, Abstract, Year, Language, Source, Document Type y Link), primero cruzando entre las mismas bases y luego consultando APIs públicas gratuitas (Crossref, OpenAlex, PubMed).
---

# completar-metadatos

## Tarea única

- Completar los campos vacíos de `data/papers.csv` antes de deduplicar y cribar.
- No elimina filas ni marca duplicados; eso lo hace `skills/deduplicar-articulos/SKILL.md`.
- No inventa datos: solo rellena con fuentes verificables y deja vacíos los casos dudosos.

## Al iniciar

- Leer `estado.json`.
- Verificar que exista `data/papers.csv`; si no existe, volver a `skills/unificar-bases/SKILL.md`.
- Reportar al investigador cuántos registros tienen cada campo vacío (`DOI`, `PubMed ID`, `Abstract`, `Year`, `Language of Original Document`, `Source`, `Document Type`, `Link`).

## Orden de completado

- **1. Cruce interno entre las mismas bases descargadas:**
  - Si dos filas coinciden por `DOI`, `PMID` o título normalizado, copiar los campos faltantes desde la fila que sí los tenga (ej. pasar `Abstract` de Scopus/WoS a PubMed, o `DOI` de Scopus/WoS a ERIC/Google Scholar).
- **2. Consulta a APIs públicas gratuitas (solo para campos aún vacíos):**
  - **PubMed (NCBI E-utilities):** para recuperar `Abstract`, `Language`, `DOI` y `Source` usando `PMID`.
  - **Crossref:** para completar `Year`, `Source`, `Document Type`, `Authors`, `Link` y `DOI` (por DOI o por título exacto).
  - **OpenAlex:** para completar `Abstract`, `DOI`, `Language`, `Year`, `Source` y `Document Type` cuando Crossref/PubMed no los tengan.
- **3. Casos ambiguos o sin coincidencia segura:**
  - **No adivinar.** Dejar el campo vacío y listarlo para revisión del investigador.

## Pasos

- Ejecutar primero el cruce interno con `skills/completar-metadatos/completar.py` (Python estándar, sin dependencias externas):
  - `python3 skills/completar-metadatos/completar.py --papers data/papers.csv`
- Mostrar cuántos campos se completaron y preguntar al investigador (con opciones múltiples) si desea continuar con las consultas a APIs públicas:
  - `python3 skills/completar-metadatos/completar.py --papers data/papers.csv --apis`
- Registrar el origen de los datos completados (ej. en el resumen del reporte y en `estado.json`).
- Mostrar al investigador un resumen de antes vs. después de campos faltantes.

## Al finalizar

- Guardar `data/papers.csv` actualizado (UTF-8).
- Actualizar `estado.json` con `fase_actual`: `"completar-metadatos"`, `paso_actual`: `"completado"` y el resumen de completado.
- Sugerir continuar con `skills/deduplicar-articulos/SKILL.md`.
