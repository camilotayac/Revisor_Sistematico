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
- `example/` — Ejemplo práctico de revisión (`estado.json`, `terminos_busqueda.md` y `formulas/`).
- `estado.json` — Archivo de estado para retomar una revisión donde quedó (se crea al iniciar cada proyecto).