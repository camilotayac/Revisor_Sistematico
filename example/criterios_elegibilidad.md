# Criterios de elegibilidad (Inclusión y Exclusión)

- **Tema:** uso de las rubricas para la calificación del aprendizaje de los estudiantes.
- **Fecha:** 2026-12-26
- **Base de respaldo:** perfil real de `example/data/selected.csv` (`900` artículos únicos).
- **Referencia PRISMA 2020:** `documentation/md/bmj.n71.full/bmj.n71.full.md` (ítem 5: criterios de elegibilidad).

## Perfil de `example/data/selected.csv` usado para decidir

- **Rango de años:** `1973–2027` (`6` sin año). `<2010`: 103 · `2010–2015`: 172 · `2016–2020`: 240 · `2021–2026`: 379.
- **Idiomas:** Inglés (`612`), sin dato (`259`), Español (`20`), otros (`9`).
- **Tipos de documento:** Artículos de revista (`367+` y `114+` ERIC), sin dato (`149`), Conferencia (`79`), PDF (`34`), Capítulo de libro (`33`), Libro (`24`).
- **Señales temáticas:** Educación superior (`330`), Validación/diseño (`233`), Ciencias de la salud (`112`), Autoevaluación/coevaluación (`108`), K-12/escolar (`69`), IA/LLM automatizada (`52`), Revisiones previas (`27`), sin resumen (`9`).

## Criterios de inclusión (`I`)

- **I1 — Tipo de documento:** Artículos originales de revista revisados por pares (*Article* / *Journal Articles*), **libros** y **capítulos de libro** (*Book* / *Book Chapter*).
- **I2 — Idioma:** Publicados en **inglés** o **español** (los registros sin dato de idioma pasan a verificación manual).
- **I3 — Periodo y nivel educativo:** **Sin límite de años** y **cualquier nivel educativo** (educación superior, K-12/escolar, formación continua, etc.).
- **I4 — Enfoque temático:** Estudios cuyo foco principal sea:
  - el **uso pedagógico de rúbricas** para calificar o evaluar el aprendizaje, desempeño o autorregulación del estudiante, **o**
  - el **diseño y validación psicométrica** de rúbricas educativas.

## Criterios de exclusión (`E`)

*(Estos códigos se usarán en la columna `Reason for rejection` de `data/selected.csv`.)*

- **E1 — Idioma no incluido:** Artículos en idiomas distintos al inglés o español.
- **E2 — Tipo de documento excluido:** Artículos de conferencia (*Conference Paper*). *(Ajustado en calibración 2/87: sí se aceptan libros y capítulos de libro.)*
- **E3 — Estudio secundario:** Revisiones sistemáticas, meta-análisis, *scoping reviews*, revisiones de literatura o bibliometrías.
- **E4 — Fuera de tema / sin uso real de rúbrica:** Estudios fuera del ámbito educativo o que solo mencionan la rúbrica de forma marginal.
- **E5 — Enfoque puramente automatizado con IA/LLM:** Estudios centrados únicamente en entrenar, evaluar o comparar modelos de IA/LLM/ChatGPT para calificación automatizada sin aporte pedagógico o de validación humana de la rúbrica.
- **E6 — Información insuficiente:** Registros sin resumen verificable (se marcan para revisión manual antes de excluir definitivamente).
