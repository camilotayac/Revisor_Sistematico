# AGENTS.md

Todo lo que se cree en este proyecto vive dentro de este repositorio (`camilotayac/Revisor_Sistematico`). No se usa configuración global.

## Al iniciar una revisión

- Leer y seguir `main.md`.

## Estructura de carpetas

- `main.md` — Orquestador principal que lee `estado.json` y dirige el proceso hacia la skill correspondiente.
- `skills/` — Carpeta donde viven todas las skills del proyecto (una subcarpeta por skill con su `SKILL.md`).
- `documentation/` — Guías y documentos de referencia (ej. PRISMA), divididos en:
  - `documentation/pdf/` — Archivos PDF originales.
  - `documentation/md/` — Versiones en Markdown de los PDFs.
- `templates/` — Plantillas limpias reutilizables (ej. `revision_template.xlsx`).
- `csv/` — Archivos CSV crudos descargados de cada base de datos (se crea automáticamente si no existe).
- `data/` — Tablas internas de trabajo en CSV UTF-8 (`papers.csv`, `selected.csv`, etc.), fáciles de leer por IA y de exportar a Excel.
- `PDF/` — Artículos de texto completo recuperados, nombrados con el `ID` numérico asignado (`PDF/1.pdf`, `PDF/2.pdf`, etc.).
- `estado.json` — Archivo de estado que indica qué se investiga, en qué paso va la revisión y qué decisiones tomó el investigador.

## Lectura de documentación

- Cuando se necesite consultar un documento de referencia (ej. PRISMA), **siempre leer el archivo `.md` dentro de `documentation/md/`**, no el PDF directamente.

## Creación de skills

- Cada skill realiza una sola tarea.
- Si una skill necesita hacer dos o más tareas, se subdivide en skills separadas y se llama a la que haga falta.
- Toda skill debe incluir sus correspondientes metadatos (frontmatter YAML con `name`, `description`, etc.).
- Escribir las instrucciones en forma de listas sencillas.
- Trabajar como en código limpio: cada responsabilidad en su propio archivo, para saber exactamente dónde modificar si algo falla.
- Usar redacción clara y sencilla para que sea fácil de leer y modificar.
- Mantener la capacidad de decisión en el investigador: la IA apoya en tareas mecánicas y propone opciones, pero no decide por el usuario.

## Interacción con el usuario

- Toda interacción con el investigador debe hacerse mediante una pregunta con opciones múltiples de respuesta.
- Incluir siempre la opción de escribir una respuesta personalizada si el investigador quiere proponer algo distinto.
- Presentar las opciones de forma clara y sencilla para facilitar la toma de decisión.

## Búsqueda bibliográfica

- Por defecto, las fórmulas de búsqueda se restringen a **título y resumen** (`TITLE-ABS` en Scopus, `TI`/`AB` en WoS y EBSCO, `[tiab]` en PubMed, `title:`/`abstract:` en ERIC).
- En Google Scholar no existe filtro de título y resumen; usar `intitle:` o documentar que busca en texto completo.
