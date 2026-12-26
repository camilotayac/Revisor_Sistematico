# main.md

Orquestador principal del proyecto. Su única función es leer `estado.json` y dirigir el proceso a la skill que corresponda, sin hacer el trabajo de las skills.

## Al iniciar

- Buscar y leer `estado.json` en la carpeta de trabajo del proyecto.
- Si `estado.json` **no existe**:
  - Preguntar al investigador qué desea investigar.
  - Crear `estado.json` con el estado inicial (`fase_actual`: `"formula-busqueda"`, `paso_actual`: `"definir-tema"`).
  - Dirigir el proceso a `skills/formula-busqueda/SKILL.md`.
- Si `estado.json` **existe**:
  - Leer `fase_actual`, `paso_actual`, `decisiones` y `pendientes`.
  - Mostrar al investigador un resumen corto de dónde va la revisión.
  - Confirmar con el investigador si desea continuar en esa fase o cambiar de paso.

## Mapa de skills

- `formula-busqueda` → `skills/formula-busqueda/SKILL.md`
  - Define marco, conceptos y bases de datos, y llama a:
    - `skills/terminos-busqueda/SKILL.md` (variantes, siglas y sinónimos en inglés)
    - `skills/formula-scopus/SKILL.md`
    - `skills/formula-wos/SKILL.md`
    - `skills/formula-pubmed/SKILL.md`
    - `skills/formula-google-scholar/SKILL.md`
    - `skills/formula-eric/SKILL.md`
    - `skills/formula-ebsco/SKILL.md`
- `refinar-busqueda` → `skills/refinar-busqueda/SKILL.md`
  - Analiza una muestra piloto (~100 artículos) y el conteo total para detectar ruido y refinar la fórmula con el investigador.
- `seguimiento-excel` → `skills/seguimiento-excel/SKILL.md`
  - Inicializa las tablas internas de trabajo en `data/*.csv` (UTF-8).
- `unificar-bases` → `skills/unificar-bases/SKILL.md`
  - Importa y estandariza las exportaciones crudas (incluyendo revista, resumen, tipo y URL) hacia `data/papers.csv`.
- `completar-metadatos` → `skills/completar-metadatos/SKILL.md`
  - Completa datos faltantes en `data/papers.csv` (primero cruce interno entre bases y luego APIs públicas: PubMed, Crossref, OpenAlex).
- `deduplicar-articulos` → `skills/deduplicar-articulos/SKILL.md`
  - Marca duplicados en `data/papers.csv` (DOI, PMID y título normalizado) y genera `data/selected.csv`.
- `criterios-elegibilidad` → `skills/criterios-elegibilidad/SKILL.md`
  - Define criterios `I1..` y `E1..` con preguntas de opción múltiple apoyadas en el perfil real de `data/selected.csv`.
- `calibracion-cribado` → `skills/calibracion-cribado/SKILL.md`
  - Calcula muestra aleatoria `n`, guía revisión ciega humano-IA (`data/calibracion_tyr.csv`) y mide acuerdo (`%` y kappa de Cohen).
- `traduccion-cientifica` → `skills/traduccion-cientifica/SKILL.md`
  - Traduce títulos y resúmenes de forma técnica, científica y concreta (sin inventar ni alucinar) cuando el investigador prefiere leer en español.
- `cribado-titulo-resumen` → `skills/cribado-titulo-resumen/SKILL.md`
  - Con la calibración aprobada, criba los `N - n` artículos restantes en `data/selected.csv` marcando dudas para revisión humana.
- `recuperacion-texto-completo` → `skills/recuperacion-texto-completo/SKILL.md`
  - Asigna `ID` numérico a los aceptados, crea `PDF/`, nombra cada archivo `PDF/<ID>.pdf`, valida concordancia y lista los faltantes.
- `exportar-excel` → `skills/exportar-excel/SKILL.md`
  - Exporta `data/*.csv` y los conteos de `estado.json` al `.xlsx` formateado usando `templates/revision_template.xlsx`.
- *(Se irán agregando nuevas entradas aquí a medida que se creen más skills en `skills/`.)*

## Regla de enrutamiento

- Si `fase_actual` coincide con una skill del mapa, cargar y seguir las instrucciones de esa skill.
- Si `fase_actual` no existe en el mapa, avisar al investigador y pedir confirmación antes de continuar.
- Al terminar una skill (`paso_actual`: `"completado"`):
  - Actualizar `estado.json`.
  - Mostrar qué se completó y preguntar al investigador si aprueba avanzar a la siguiente fase.
  - No pasar a otra skill sin decisión explícita del investigador.

## Regla general

- `main.md` solo coordina y dirige; cada tarea específica vive en su propia skill dentro de `skills/`.
- La IA apoya en lo mecánico y ayuda a pensar, pero el investigador siempre decide.
