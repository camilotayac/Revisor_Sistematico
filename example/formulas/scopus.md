# Fórmula de búsqueda — Scopus (Iteración 2, refinada)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Campos principales:** `TITLE(...)` para rúbricas + `TITLE-ABS(...)` para calificación/evaluación y aprendizaje de los estudiantes.

## Pegar en **Advanced document search >** (una sola línea)

```text
TITLE(rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based") AND TITLE-ABS(grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment") AND TITLE-ABS("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner*)
```

## Historial de refinamiento

- **Iteración 1:** `TITLE-ABS(...)` en los 3 bloques (con la palabra suelta `learning`) → **> 7.000 resultados**.
  - Muestra piloto (100 artículos): 48/100 entraron solo por `learning` genérico (ruido de IA/medicina/ingeniería); solo 8/100 tenían `rubric*` en el título.
- **Iteración 2 (actual):**
  - Se conservan Grupo 3 (uso pedagógico de rúbricas) y Grupo 4 (diseño y validación psicométrica).
  - Se **exige `rubric*` en el título** (`TITLE(...)`).
  - Se **elimina la palabra suelta `learning`** del Bloque 3.
- **Pendiente de validar:** ejecutar la Iteración 2 en Scopus y anotar el nuevo total de resultados.
