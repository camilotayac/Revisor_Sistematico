---
name: calibracion-cribado
description: Calcula una muestra aleatoria estadísticamente significativa (n) de data/selected.csv y ejecuta una revisión ciega conjunta (investigador primero, luego comparación con la IA) para calibrar criterios y medir acuerdo (%% y kappa de Cohen).
---

# calibracion-cribado

## Tarea única

- Calcular y extraer una muestra aleatoria reproducible `n` de `data/selected.csv`.
- Guiar la **revisión a ciegas** entre investigador e IA en `data/calibracion_tyr.csv`, midiendo el acuerdo (`%` y **kappa de Cohen**) antes de cribar el resto de la base.
- No criba los `N - n` artículos restantes; eso lo hace `skills/cribado-titulo-resumen/SKILL.md` una vez aprobada la calibración.

## Al iniciar

- Leer `estado.json` y verificar que existan:
  - `data/selected.csv`
  - `criterios_inclusion` y `criterios_exclusion` (si faltan, llamar a `skills/criterios-elegibilidad/SKILL.md`).
- Verificar si ya existe `data/calibracion_tyr.csv`.
- Si **no existe**, generar la muestra usando el script reutilizable (Python estándar, sin dependencias):
  - `python3 skills/calibracion-cribado/muestra_aleatoria.py --selected data/selected.csv --output data/calibracion_tyr.csv --z 1.96 --margin 0.10 --seed 42`
  - Parámetro por defecto acordado: **95% de confianza (`Z=1.96`), ±10% de margen de error (`e=0.10`), `p=0.5`** (ej. para `N = 900`, `n = 87`).
- Guardar `seed`, `N`, `n`, `confianza` y `margen_error` en `estado.json`.

## Protocolo de calibración a ciegas

- Verificar en `estado.json` el campo `idioma_lectura` (`"es"` o `"en"`).
- Si **no está definido**, preguntar con opciones múltiples al investigador si prefiere revisar los títulos y resúmenes en **español** o en **inglés**, y guardar la respuesta en `estado.json`.
- Si eligió **español (`"es"`)**, llamar a `skills/traduccion-cientifica/SKILL.md` para traducir cada título y resumen de forma técnica y fiel antes de mostrarlo (sin sobrescribir el original en el CSV).
- Presentar al investigador **un artículo o lote pequeño a la vez** de `data/calibracion_tyr.csv` mostrando: `#`, `Year`, `Document Type`, `Language`, `Title` y `Abstract`.
- **Regla ciega:** **no mostrar la propuesta de la IA** antes de que el investigador decida.
- Pedir al investigador con opciones múltiples:
  - **Aceptar (`Yes`)**
  - **Rechazar (`No` + código `E1..E6`)**
  - Nota corta opcional (útil para afinar el criterio en casos frontera).
- Guardar `decision_investigador`, `razon_investigador` y `nota_investigador` en `data/calibracion_tyr.csv` (y sincronizar `Yes`/`No` en `data/selected.csv`).
- **Después** de registrar la decisión humana, guardar y mostrar la evaluación de la IA (`propuesta_ia`, `razon_ia`, `coincide`).
- **Si hay desacuerdo (`coincide = No`), NO avanzar todavía al siguiente artículo:** mostrar inmediatamente un menú de opciones múltiples para resolverlo:
  - **La IA tiene razón** (actualizar la decisión del investigador y la razón).
  - **El investigador tiene la razón** (mantener la decisión humana y anotar el criterio aprendido).
  - **Ajustar o agregar un criterio / parámetro** (`I1..` o `E1..` en `criterios_elegibilidad.md` y `estado.json`).
  - **Marcar como dudoso** para revisarlo en texto completo.
- Actualizar `data/calibracion_tyr.csv` y `data/selected.csv` con la resolución aprobada antes de pasar al siguiente artículo.

## Medición de confianza

- Ejecutar:
  - `python3 skills/calibracion-cribado/muestra_aleatoria.py --output data/calibracion_tyr.csv --stats`
- Reportar **% de acuerdo simple** y **kappa de Cohen (`κ`)**.
- **Decisión del investigador:** al terminar la muestra `n`, el investigador decide si la IA quedó suficientemente calibrada para pasar a `skills/cribado-titulo-resumen/SKILL.md` o si se deben ajustar criterios/notas antes.

## Al finalizar (o al pausar)

- Guardar `data/calibracion_tyr.csv` y `data/selected.csv` actualizados.
- Actualizar `estado.json` con:
  - `fase_actual`: `"calibracion-cribado"`
  - `paso_actual`: progreso exacto (ej. `"10-de-87"` o `"completado"`)
  - `calibracion`: `N`, `n`, `seed`, `evaluados`, `acuerdo_pct`, `kappa`.
