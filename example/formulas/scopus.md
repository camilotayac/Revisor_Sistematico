# Fórmula de búsqueda — Scopus (Iteración 2, APROBADA)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Campos principales:** `TITLE(...)` para rúbricas + `TITLE-ABS(...)` para calificación/evaluación y aprendizaje de los estudiantes.
- **Resultados obtenidos:** **592** (aprobado por el investigador).

## Pegar en **Advanced document search >** (una sola línea)

```text
TITLE(rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based") AND TITLE-ABS(grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment") AND TITLE-ABS("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner*)
```

## Historial de refinamiento

- **Iteración 1:** `TITLE-ABS(...)` en los 3 bloques (con la palabra suelta `learning`) → **> 7.000 resultados**.
- **Iteración 2 (APROBADA):** `TITLE(...)` para rúbricas y eliminación de `learning` suelto en Bloque 3 → **592 resultados**.
- **Siguiente paso:** exportar los 592 resultados en CSV y unirlos con las demás bases en `unificar-bases`.
