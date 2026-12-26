# Fórmula de búsqueda — Web of Science (Core Collection, Título y resumen)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Colección recomendada:** **Web of Science Core Collection** (evitar *All Databases*).
- **Campos principales:** `TI=` (título) y `AB=` (resumen) — sin *Keywords*.

## Fórmula lista para pegar en Web of Science

```text
(
  TI=(rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based")
  OR AB=(rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based")
)
AND
(
  TI=(grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment")
  OR AB=(grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment")
)
AND
(
  TI=("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner* OR learning)
  OR AB=("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner* OR learning)
)
```

## Notas para revisión del investigador

- **Ajuste aplicado:** se reemplazó `TS=` (que incluía keywords) por `TI=(...) OR AB=(...)` en cada bloque para buscar **solo en título y resumen**.
- **Validación de comodines:** todas las raíces antes de `*` tienen al menos 3 caracteres.
- **Pendiente de validar:** ejecutar la búsqueda piloto y anotar el número de resultados encontrados.
