# Fórmula de búsqueda — Scopus (Título y resumen)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Campo principal:** `TITLE-ABS` (solo título y resumen).

## Fórmula lista para pegar en Scopus

```text
TITLE-ABS(
  (rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based")
  AND
  (grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment")
  AND
  ("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner* OR learning)
)
```

## Notas para revisión del investigador

- **Ajuste aplicado:** se restringió a `TITLE-ABS(...)` (título y resumen únicamente, sin `KEY`).
- **Ajuste previo:** se reemplazaron `grad*` y `mark*` por `(grade OR grades OR grading)` y `(mark OR marks OR marking)` para reducir ruido.
- **Filtros opcionales en Scopus:** rango de años (`PUBYEAR > 2014`), tipo de documento (`LIMIT-TO(DOCTYPE, "ar")`), idioma (`LIMIT-TO(LANGUAGE, "English")`).
- **Pendiente de validar:** ejecutar la búsqueda piloto y anotar el número de resultados encontrados.
