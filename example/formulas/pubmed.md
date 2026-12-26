# Fórmula de búsqueda — PubMed

- **Fecha:** 2026-12-26
- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Idioma de búsqueda:** inglés (`en`)
- **Enfoque:** combina términos controlados `[MeSH]` y texto libre `[tiab]`, con operadores booleanos en **MAYÚSCULAS**.

## Fórmula lista para pegar en PubMed

```text
(
  rubric*[tiab] OR "scoring rubric"[tiab] OR "grading rubric"[tiab] OR "assessment rubric"[tiab] OR "evaluation rubric"[tiab] OR "analytic rubric"[tiab] OR "holistic rubric"[tiab] OR "rubric-based"[tiab]
)
AND
(
  "Educational Measurement"[MeSH] OR grade[tiab] OR grades[tiab] OR grading[tiab] OR scor*[tiab] OR mark[tiab] OR marks[tiab] OR marking[tiab] OR assess*[tiab] OR evaluat*[tiab] OR "formative assessment"[tiab] OR "summative assessment"[tiab] OR "performance assessment"[tiab] OR "self-assessment"[tiab] OR "peer assessment"[tiab]
)
AND
(
  "Learning"[MeSH] OR "Students"[MeSH] OR "student learning"[tiab] OR "learning outcomes"[tiab] OR "learning gains"[tiab] OR "student performance"[tiab] OR "academic performance"[tiab] OR "academic achievement"[tiab] OR "student achievement"[tiab] OR "student outcomes"[tiab] OR learner*[tiab] OR learning[tiab]
)
```

## Notas para revisión del investigador

- **Ajuste aplicado:** se reemplazaron `grad*[tiab]` y `mark*[tiab]` por términos explícitos (`grade/grades/grading` y `mark/marks/marking`) para reducir ruido.
- **Alcance de PubMed:** al ser biomédica, recuperará sobre todo estudios sobre rúbricas en educación médica, enfermería y ciencias de la salud.
- **Validación MeSH:** ningún término `[MeSH]` lleva truncamiento `*`.
- **Pendiente de validar:** ejecutar la búsqueda piloto y anotar el número de resultados encontrados.
