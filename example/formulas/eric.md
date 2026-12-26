# Fórmula de búsqueda — ERIC (Iteración 2)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Campos:** `title:` para rúbricas + `title:`/`abstract:` para calificación y aprendizaje.

## Versión para `eric.ed.gov` (una sola línea)

```text
title:(rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based") AND (title:(grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment") OR abstract:(grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment")) AND (title:("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner*) OR abstract:("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner*))
```

## Cambios replicados desde Scopus (Iteración 2)

- Bloque 1 restringido solo a **título** (`title:`).
- Eliminada la palabra suelta `learning` del Bloque 3.
- Sin `descriptor:`.
- **Pendiente:** ejecutar y anotar total de resultados + exportar en RIS/CSV.
