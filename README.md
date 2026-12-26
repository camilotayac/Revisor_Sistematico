# Revisor_Sistematico

Repositorio para realizar revisiones sistemáticas de literatura apoyadas en la metodología **PRISMA** y otras metodologías complementarias.

## Principio central

- La inteligencia artificial se usa para apoyar en **tareas mecánicas** (organizar, filtrar inicialmente, extraer datos base, verificar consistencia y formatear).
- El **investigador conserva siempre la capacidad de decisión** crítica, metodológica y conceptual.
- La IA **nos ayuda a pensar** y a cuestionar mejor el trabajo, sin reemplazar el criterio humano.

## Forma de trabajo

- Todo el proyecto vive dentro de este repositorio; no se usa configuración global.
- Las reglas generales del agente están en [`AGENTS.md`](AGENTS.md).
- El progreso y las decisiones de la revisión se guardan en `estado.json`.
- Cada skill se diseña con enfoque de código limpio:
  - Una skill realiza una sola tarea.
  - Si hace dos o más tareas, se subdivide en otra skill.
  - Incluye metadatos YAML y se escribe en listas sencillas para poder leerla y modificarla fácilmente.

## Estructura del repositorio

- `README.md` — Descripción general y principios del proyecto.
- `AGENTS.md` — Reglas generales del proyecto y lineamientos para crear skills.
- `main.md` — Orquestador principal: lee `estado.json` y dirige el proceso a la skill correspondiente.
- `skills/` — Skills locales del proyecto (una carpeta por skill).
- `documentation/` — Guías metodológicas de referencia (`pdf/` para originales y `md/` para lectura en Markdown).
- `templates/` — Plantillas limpias reutilizables (como `revision_template.xlsx`).
- `csv/` — Archivos CSV crudos descargados de las búsquedas en cada base de datos.
- `data/` — Tablas internas de trabajo en CSV UTF-8 (fáciles de leer por IA, Git y exportar a `.xlsx`).
- `PDF/` — Artículos recuperados nombrados por `ID` numérico (`PDF/1.pdf`, `PDF/2.pdf`, etc.).
- `example/` — Ejemplo práctico de revisión (`estado.json`, `terminos_busqueda.md` y `formulas/`).
- `estado.json` — Archivo de estado para retomar una revisión donde quedó (se crea al iniciar cada proyecto).

## Flujo de skills

```text
+-------------------------------------------------------------------+
|  AGENTS.md  (reglas generales: 1 skill = 1 tarea, opciones        |
|  múltiples, solo título y resumen, leer siempre .md de PRISMA)    |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|  main.md  (orquestador / cerebro operativo)                       |
|  Lee estado.json  <---------->  estado.json (memoria y progreso)  |
+---------------------------------+---------------------------------+
                                  |
   +------------------------------+------------------------------+
   |                              |                              |
   v                              |                              v
[1. BUSQUEDA]                     |                    [REFERENCIA PRISMA]
+-----------------------+         |                    documentation/md/
| formula-busqueda      |         |                    bmj.n71.full.md
+-----------+-----------+         |
            |                     |
            v                     |
+-----------------------+         |
| terminos-busqueda     |         |
| (sinonimos/siglas EN) |         |
+-----------+-----------+         |
            |                     |
            v                     |
  +---------+---------+-----------+---------+-----------+---------+
  |         |         |           |         |           |         |
  v         v         v           v         v           v         |
formula- formula- formula-    formula-  formula-   formula-       |
 scopus    wos     pubmed       eric     ebsco   google-scholar   |
  |         |         |           |         |           |         |
  +---------+---------+-----------+---------+-----------+         |
            |                                                     |
            v                                                     |
+-----------------------+   (si hay mucho ruido,                  |
| refinar-busqueda      |---- ajusta formula y                    |
| (piloto ~100 en CSV,  |<--- vuelve a probar)                    |
|  solo titulo/resumen) |                                         |
+-----------+-----------+                                         |
            |                                                     |
            v                                                     |
[2. ORGANIZACION Y LIMPIEZA]                                      |
+-----------------------+                                         |
| seguimiento-excel     |  (crea estructura data/*.csv)           |
+-----------+-----------+                                         |
            |                                                     |
            v                                                     |
+-----------------------+                                         |
| unificar-bases        |  (crea/usa csv/ -> une en data/papers.csv
| (incluye revista,     |   con metadatos recomendados)           |
|  resumen, tipo, link) |                                         |
+-----------+-----------+                                         |
            |                                                     |
            v                                                     |
+-----------------------+                                         |
| completar-metadatos   |  (1. cruce interno entre bases          |
| (rellena vacios)      |   2. APIs: PubMed, Crossref, OpenAlex)  |
+-----------+-----------+                                         |
            |                                                     |
            v                                                     |
+-----------------------+                                         |
| deduplicar-articulos  |  (DOI, PMID, titulo normalizado;        |
| (no borra filas;      |   casos dudosos -> decision humana)     |
|  saca data/selected.csv)                                        |
+-----------+-----------+                                         |
            |                                                     |
            v                                                     |
[3. CRIBADO]                                                      |
+-----------------------+                                         |
| cribado-titulo-resumen|  (lotes 10-25, propone Incluir/Excluir/ |
| (decision humana)     |   Dudoso -> escribe en data/selected.csv|
+-----------+-----------+                                         |
            |                                                     |
            v                                                     |
[EXPORTACION (en cualquier momento)]                              |
+-----------------------+                                         |
| exportar-excel        |  (data/*.csv + templates/revision_      |
|                       |   template.xlsx -> .xlsx formateado)    |
+-----------------------+
```