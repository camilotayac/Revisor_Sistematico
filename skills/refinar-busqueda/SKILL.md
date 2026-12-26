---
name: refinar-busqueda
description: Analiza una muestra piloto (~100 artículos exportados de una base principal como Scopus) y su conteo total para detectar ruido, preguntar al investigador qué sí y qué no busca, y refinar la fórmula de búsqueda.
---

# refinar-busqueda

## Tarea única

- Evaluar la precisión y el ruido de una fórmula de búsqueda usando una **muestra piloto** (ej. 100 artículos de Scopus u otra base principal) y el **número total de resultados**.
- No unifica todas las bases ni realiza el cribado final de PRISMA; solo ayuda a refinar la fórmula hasta lograr una cantidad manejable y relevante.

## Al iniciar

- Leer `estado.json` y tomar `tema_investigacion`, `conceptos` y la base usada como piloto (ej. `Scopus`).
- Pedir al investigador:
  - El **número total de resultados** que arrojó la base piloto.
  - Un archivo de **muestra piloto** (ej. los primeros 100 artículos exportados).
  - **Recomendación:** descargar en **formato CSV** incluyendo **solo título y resumen**, para que el archivo sea ligero, rápido de leer y se enfoque en el contenido clave.

## Qué analizar en la muestra piloto

- **Temas principales** encontrados en los títulos y resúmenes (agrupados en categorías cortas).
- **Artículos fuera de tema (ruido):** qué palabras o combinaciones los están trayendo (ej. términos demasiado amplios como `learning`, `assess*`, `evaluat*`, `scor*`).
- **Nivel educativo, población o contexto** que aparece con más frecuencia.
- **Términos nuevos o variantes útiles** que aparecen en los artículos claramente relevantes.

## Pasos

- Mostrar al investigador un resumen claro y sencillo de:
  - Total de resultados vs. tamaño de la muestra revisada.
  - Qué temas aparecieron en la muestra (con ejemplos de 2 o 3 títulos por grupo).
- **Decisión del investigador (opciones múltiples):**
  - Qué grupos temáticos **sí** corresponden a lo que busca.
  - Qué grupos temáticos **no** corresponden (son ruido).
  - Si quiere acotar por contexto, tipo de estudio, rango de años, proximidad (`W/n` / `NEAR/x`) o eliminar términos muy amplios.
- Proponer ajustes concretos a la fórmula piloto (explicando en una línea qué se quita, agrega o restringe y por qué).
- Pedir al investigador que vuelva a probar la fórmula refinada en la base piloto y reporte el nuevo conteo (repetir este ciclo si sigue siendo muy alta o muy baja).

## Al finalizar

- Registrar en `estado.json`:
  - `fase_actual`: `"refinar-busqueda"`
  - `paso_actual`: `"completado"` (cuando el investigador apruebe el conteo y la fórmula piloto).
  - Cada iteración de refinamiento en `decisiones` (conteo anterior → ajuste → nuevo conteo).
- Llamar a las sub-skills de las bases elegidas (`formula-scopus`, `formula-wos`, `formula-pubmed`, `formula-eric`, `formula-ebsco`, `formula-google-scholar`) para replicar los ajustes aprobados en todas las fórmulas.
