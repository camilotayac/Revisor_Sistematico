---
name: criterios-elegibilidad
description: Define y aprueba los criterios de inclusión y exclusión para una revisión sistemática, apoyándose en el perfil real de los artículos en data/selected.csv y haciendo preguntas con opciones múltiples al investigador.
---

# criterios-elegibilidad

## Tarea única

- Ayudar al investigador a definir criterios claros, medibles y sin ambigüedad de **inclusión** y **exclusión** antes del cribado por título y resumen.
- No realiza el cribado de artículos; solo construye y guarda los criterios aprobados en `estado.json` y `criterios_elegibilidad.md`.

## Al iniciar

- Leer `estado.json` (`tema_investigacion`, `marco`, `conceptos`).
- Leer `data/selected.csv` (si existe) para obtener un **perfil real** de los artículos candidatos:
  - Rango de años de publicación y distribución por década/lustro.
  - Idiomas presentes.
  - Tipos de documento (`Article`, `Conference Paper`, `Review`, `Book`, etc.).
  - Niveles educativos / poblaciones más frecuentes.
  - Temas transversales frecuentes que suelen generar duda (ej. IA/LLM, estudios secundarios/revisiones, solo validación psicométrica, artículos sin resumen).
- Consultar `documentation/md/bmj.n71.full/bmj.n71.full.md` si se requiere verificar el reporte PRISMA 2020 de criterios de elegibilidad (ítem 5).

## Pasos

- Mostrar al investigador el resumen cuantitativo de `data/selected.csv` para que sus decisiones estén respaldadas por datos reales.
- Hacer **varias preguntas con opciones múltiples** (de forma clara y agrupada) para cubrir:
  - **Rango de años** de publicación.
  - **Idiomas** aceptados.
  - **Tipos de documento** incluidos y excluidos (artículos empíricos, conferencias, tesis, capítulos de libro, revisiones).
  - **Población / nivel educativo** (todos, solo educación superior, solo escolar/K-12, etc.).
  - **Enfoque de la rúbrica / intervención** (uso pedagógico, diseño/validación psicométrica, calificación automatizada con IA/LLM, etc.).
  - **Criterios de resultado** (¿debe medir aprendizaje/desempeño o basta describir la experiencia?).
- Redactar los criterios finales en dos listas numeradas y codificadas:
  - `I1, I2, I3...` — Criterios de **inclusión**.
  - `E1, E2, E3...` — Criterios de **exclusión** (estos mismos códigos se usan luego en `Reason for rejection`).
- **Decisión del investigador:** pedir aprobación explícita (o ajustes) sobre las listas `I` y `E`.

## Al finalizar

- Guardar `criterios_elegibilidad.md` en la carpeta de trabajo con los criterios `I` y `E` y el perfil de `data/selected.csv` que los respalda.
- Actualizar `estado.json` con:
  - `fase_actual`: `"criterios-elegibilidad"`
  - `paso_actual`: `"completado"`
  - `criterios_inclusion`: lista de criterios `I1...`
  - `criterios_exclusion`: lista de criterios `E1...`
- Ofrecer continuar con `skills/cribado-titulo-resumen/SKILL.md`.
