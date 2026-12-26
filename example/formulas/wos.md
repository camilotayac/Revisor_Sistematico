# Fórmula de búsqueda — Web of Science (Core Collection)

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Colección recomendada:** **Web of Science Core Collection** (evitar *All Databases*).
- **Campo principal:** `TS=` (*Topic*: título, resumen, keywords de autor y Keywords Plus).

## Fórmula lista para pegar en Web of Science

```text
TS=(
  (rubric* OR "scoring rubric" OR "grading rubric" OR "assessment rubric" OR "evaluation rubric" OR "analytic rubric" OR "holistic rubric" OR "rubric-based")
  AND
  (grade OR grades OR grading OR scor* OR mark OR marks OR marking OR assess* OR evaluat* OR "formative assessment" OR "summative assessment" OR "performance assessment" OR "self-assessment" OR "peer assessment")
  AND
  ("student learning" OR "learning outcomes" OR "learning gains" OR "student performance" OR "academic performance" OR "academic achievement" OR "student achievement" OR "student outcomes" OR learner* OR learning)
)
```

## Notas para revisión del investigador

- **Ajuste aplicado:** se reemplazaron `grad*` y `mark*` por `(grade OR grades OR grading)` y `(mark OR marks OR marking)` para reducir ruido.
- **Validación de comodines:** todas las raíces antes de `*` tienen al menos 3 caracteres.
- **Filtros opcionales en Web of Science (decisión del investigador):**
  - Años de publicación.
  - Tipo de documento (*Article*).
  - Idioma (*English*).
- **Pendiente de validar:** ejecutar la búsqueda piloto y anotar el número de resultados encontrados.
