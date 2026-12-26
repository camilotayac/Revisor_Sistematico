---
name: recuperacion-texto-completo
description: Asigna un ID numérico a cada artículo aceptado en título y resumen, crea la carpeta PDF/, guarda y nombra cada archivo como PDF/<ID>.pdf, valida que el contenido concuerde con el artículo y lista los no recuperados para el investigador.
---

# recuperacion-texto-completo

## Tarea única

- Gestionar la recuperación, el nombrado por `ID` numérico y la validación de concordancia de los PDFs de los artículos aceptados en `data/selected.csv`.
- No realiza evaluación de sesgo ni extracción de datos; solo prepara `PDF/<ID>.pdf` y `data/accepted_and_recovered.csv`.

## Al iniciar

- Leer `estado.json` y verificar que exista `data/selected.csv` con artículos marcados `Accepted based on title and abstract = Yes`.
- Consultar `documentation/md/bmj.n71.full/bmj.n71.full.md` si se requiere verificar el conteo PRISMA 2020 (*Reports sought for retrieval* y *Reports not retrieved*).

## Convención de carpeta y nombres

- Crear la carpeta `PDF/` en la carpeta de trabajo si **no existe**.
- Asignar un **`ID` numérico secuencial** (`1`, `2`, `3`, ...) a cada artículo aceptado en `data/accepted_and_recovered.csv`.
- Una vez asignado un `ID`, **no cambiarlo** en ejecuciones futuras.
- Cada PDF recuperado debe guardarse exactamente como **`PDF/<ID>.pdf`** (ej. `PDF/1.pdf`, `PDF/2.pdf`).

## Pasos

- **1. Inicializar lista y carpeta `PDF/`:**
  - `python3 skills/recuperacion-texto-completo/gestionar_pdfs.py --init --selected data/selected.csv --output data/accepted_and_recovered.csv --pdf-dir PDF`
- **2. Recuperación de PDFs:**
  - Intentar descargar PDFs de acceso abierto legítimo (OpenAlex, Unpaywall con `--email` opcional, PMC y ERIC `files.eric.ed.gov`):
    - `python3 skills/recuperacion-texto-completo/gestionar_pdfs.py --download-oa --accepted data/accepted_and_recovered.csv --pdf-dir PDF`
    - Usar `--max 10` para probar primero con un lote pequeño antes de correr todo.
    - Nunca elude muros de pago ni CAPTCHAs; si un enlace no entrega un PDF real (`%PDF-`), no se guarda.
  - Recibir también los PDFs descargados manualmente por el investigador y renombrarlos como `PDF/<ID>.pdf`.
- **3. Validación de concordancia del PDF:**
  - `python3 skills/recuperacion-texto-completo/gestionar_pdfs.py --validate --accepted data/accepted_and_recovered.csv --pdf-dir PDF`
  - Verifica que el archivo sea un PDF válido (`%PDF`) y compara sus primeras páginas con el registro esperado:
    - Coincidencia exacta de **`DOI`** → `OK`.
    - Alta coincidencia de palabras del **`Title`** (y opcionalmente `Year`) → `OK`.
    - Coincidencia parcial o sin texto extraíble (ej. PDF escaneado) → `REVISAR` (nunca aprobar a ciegas; avisar al investigador).
    - Archivo dañado o contenido distinto → `INVALIDO` / `NO_COINCIDE` (avisar al investigador).
- **4. Artículos no recuperados:**
  - `python3 skills/recuperacion-texto-completo/gestionar_pdfs.py --pending --accepted data/accepted_and_recovered.csv --pdf-dir PDF`
  - Mostrar al investigador la lista de faltantes (`ID`, `Year`, `DOI`, `Link`, `Title`) para que intente encontrarlos o confirme marcarlos como `Recovery = No` (*Reports not retrieved*).

## Al finalizar (o al pausar)

- Guardar `data/accepted_and_recovered.csv` y sincronizar la columna `Recovery` (`Yes`/`No`) en `data/selected.csv`.
- Actualizar `estado.json` con:
  - `fase_actual`: `"recuperacion-texto-completo"`
  - `paso_actual`: progreso exacto (ej. `"20-de-589"` o `"completado"`)
  - `recuperacion`: `buscados`, `recuperados_validados`, `por_revisar`, `no_recuperados`.
