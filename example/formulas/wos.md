# Fórmula de búsqueda — Web of Science (Core Collection, Iteración 2)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Colección:** **Web of Science Core Collection** → **Advanced Search** (Query Preview).
- **Campos:** `TI=` (título) para rúbricas + `TI=` o `AB=` (título y resumen) para calificación y aprendizaje.

## Pegar en una sola línea

```text
TI=(rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based") AND (TI=(grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment") OR AB=(grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment")) AND (TI=("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner*) OR AB=("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner*))
```

## Cambios replicados desde Scopus (Iteración 2)

- Bloque 1 restringido solo a **título** (`TI=`).
- Eliminada la palabra suelta `learning` del Bloque 3.
- Reemplazados `grad*`/`mark*` por términos explícitos.
- **Pendiente:** ejecutar y anotar total de resultados + exportar en Excel/RIS/Tab delimited.
