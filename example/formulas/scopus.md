# Fórmula de búsqueda — Scopus (Título y resumen)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Campo principal:** `TITLE-ABS` (solo título y resumen).

## Opción 1 (recomendada): pegar en **Advanced document search**

Clic en **Advanced document search >** y pegar en una sola línea:

```text
TITLE-ABS((rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based") AND (grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment") AND ("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner* OR learning))
```

## Opción 2: pegar en la **caja básica** (*Documents*)

Cambiar **Search within** a **Article title, Abstract** y pegar **sin** `TITLE-ABS(...)`:

```text
(rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based") AND (grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment") AND ("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner* OR learning)
```

## Notas para revisión del investigador

- **Error común corregido:** si se pega `TITLE-ABS(...)` en la caja básica con *Search within: Article title, Abstract, Keywords*, Scopus la envuelve automáticamente como `TITLE-ABS-KEY(TITLE-ABS(...))` y devuelve **0 resultados**.
- **Ajuste aplicado:** solo título y resumen (`TITLE-ABS`), sin `grad*` ni `mark*`.
- **Pendiente de validar:** ejecutar la búsqueda piloto y anotar el número de resultados encontrados.
