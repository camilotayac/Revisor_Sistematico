# Fórmula de búsqueda — PubMed (Iteración 2)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Campos:** `[ti]` (título) para rúbricas + `[tiab]` (título y resumen) para calificación y aprendizaje.

## Pegar en una sola línea

```text
(rubric*[ti] OR "scoring rubric"[ti] OR "grading rubric"[ti] OR "assessment rubric"[ti] OR "evaluation rubric"[ti] OR "analytic rubric"[ti] OR "holistic rubric"[ti] OR "rubric-based"[ti]) AND (grade[tiab] OR grades[tiab] OR grading[tiab] OR scor*[tiab] OR mark[tiab] OR marks[tiab] OR marking[tiab] OR assess*[tiab] OR evaluat*[tiab] OR "formative assessment"[tiab] OR "summative assessment"[tiab] OR "performance assessment"[tiab] OR "self-assessment"[tiab] OR "peer assessment"[tiab]) AND ("student learning"[tiab] OR "learning outcomes"[tiab] OR "learning gains"[tiab] OR "student performance"[tiab] OR "academic performance"[tiab] OR "academic achievement"[tiab] OR "student achievement"[tiab] OR "student outcomes"[tiab] OR learner*[tiab])
```

## Cambios replicados desde Scopus (Iteración 2)

- Bloque 1 restringido solo a **título** (`[ti]`).
- Eliminada la palabra suelta `learning` del Bloque 3.
- Sin `[MeSH]`, booleanos en **MAYÚSCULAS**.
- **Pendiente:** ejecutar y anotar total de resultados + exportar en CSV.
