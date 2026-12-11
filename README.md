# investing-meetings

Repositorio personal de vídeos, webinars, transcripciones y análisis de inversión e IA.

> **Agentes:** el enrutado por pregunta está en `AGENTS.md`. Este archivo es la referencia de
> estructura, convenciones y comandos.

## Estructura

```
finance/                        fuentes y conocimiento de finanzas
  videos/                       todas las transcripciones de vídeo y webinar
    la-pizarra-de-andres/       vídeos del canal La Pizarra de Andrés
    myinvestor-webinars/        webinars y entrevistas de MyInvestor
      catalogo.md               catálogo generado de los webinars y su estado
    myinvestor/                  grabaciones de otros eventos de MyInvestor
    el-arte-de-invertir/        canal El Arte de Invertir
    others/                     piezas sueltas de otros canales (Big Think, ...)
  conocimiento/                 base de reglas, criterios por tema, ejercicios y fuentes
    README.md                   índice de la base y criterio para clasificar enseñanzas
  reference/                    glosarios de nombres y términos financieros
investment/                     inversión aplicada
  portfolio/                    las dos carteras reales (no se consolidan)
    README.md                   mapa de las carteras y sus reglas
    cartera-myinvestor/         MyInvestor: 97.000 € (manual + Rock), la foto
    cartera-myinvestor-propuesta/ la propuesta final de MyInvestor (sin ejecutar)
    cartera-renta4/             Renta 4 Banco: 34.769 €
  laboratorio-carteras/         los diseños a estudio: no se ejecutan ni se consolidan
    README.md                   mapa de las 25 propuestas y 1 cartera de un tercero
  fondos-myinvestor/            BD de fondos de MyInvestor (2.007 fichas en 12 carpetas de clase:
                                205 del volcado MCP detenido + snapshot completo de 1.980 fondos de
                                listado-app; ver su README.md)
  reports/                      informes de canal, síntesis y auditorías (el `type` los distingue)
ai/                             IA
  dev-docs-explained/           Dev Docs Explained (agentes, Claude, LLMs)
  ai-engineer/                  charlas de AI Engineer: NYC 2026 y Code Summit 2026
    catalogo.md                 catálogo generado de las charlas y su estado
  reports/                      informes y síntesis de IA
  reference/                    glosarios de nombres y términos de IA
tools/                          catálogo de webinars, generador de INDEX.md y verificación
ytpipe/                         CLI que descarga la transcripción de YouTube
.agents/skills/                 skills del agente
AGENTS.md · INDEX.md            enrutado · índice generado de artefactos
```

Cada vídeo o reunión es una carpeta `YYYY-MM-DD-<slug>/` dentro de la subcarpeta de su fuente:
`finance/videos/<fuente>/` para los vídeos de finanzas y `<categoria>/<fuente>/` para el resto
(hoy `ai/dev-docs-explained/` y `ai/ai-engineer/`).

| Archivo | Contenido | ¿Se edita? |
| --- | --- | --- |
| `transcript.json` | Transcripción estructurada (fuente de verdad) | **Nunca** |
| `invest-<canal>-<slug>.txt` | Transcripción literal con marcas de tiempo | **Nunca** |
| `summary.md` | Resumen con frontmatter YAML | Sí, es el entregable |

## Convenciones

- **Nombres de carpeta:** `YYYY-MM-DD-<slug-kebab-sin-acentos>`, ≤10 palabras tras la fecha.
- **Nombres de archivo:** `YYYY-MM-DD-<slug>.md`, kebab-case, sin acentos. Los resúmenes de
  reunión se llaman siempre `summary.md`.
- **Frontmatter YAML** obligatorio en todo `.md`:

  ```yaml
  ---
  title: "…"
  date: YYYY-MM-DD
  type: meeting-summary | channel-report | synthesis | revision | portfolio-audit
      | portfolio-snapshot | portfolio-diagnosis | portfolio-proposal
      | portfolio-analysis | portfolio-review | portfolio-research
      | portfolio-alternative | reference
  category: ai | finance | cross
  tags: [ … ]
  status: draft | final | living | propuesta | superseded | frozen | research
  source: "…"        # opcional, URL del vídeo o de la reunión
  related: [ … ]     # opcional, rutas del repositorio
  ---
  ```

- Un artefacto = un tema. Para relacionar, usa `related:` en lugar de duplicar contenido.
- Tras crear, mover o borrar artefactos: `python3 tools/build_index.py`.

## Skills

Las skills viven en `.agents/skills/` (`ingest-meeting`, `ingest-channel`,
`ingest-webinars`, `ingest-charlas-ia`, `informe-semanal`, `revision-cartera`,
`cribado-acciones`, `cartera-andres`); cuándo usar cada una, en `AGENTS.md`.

## Reports: qué es cada uno

`investment/reports/` y `ai/reports/` son las salidas analíticas. Cada documento tiene un trabajo distinto y ninguno
repite al otro.

| `type` | Qué contiene | Cuándo se escribe |
| --- | --- | --- |
| `channel-report` | **Acta de una tanda**: vídeos analizados, hilos comunes, discrepancias, riesgos, menciones con cifra y postura, qué se puede comprar. Solo hechos, con cita y minuto. | Al ingerir N vídeos de un canal |
| `synthesis` | **Juicio propio sobre un periodo**: foto en una página, dónde se contradicen, qué no dar por bueno, plan de acción y señales a vigilar. | Al cerrar un periodo o cuando hay dos o más tandas |
| `revision` | **Auditoría de resúmenes**: qué decía el resumen, qué dice la transcripción, qué se corrigió. | Tras una ingesta con revisión adversarial |

En `investment/portfolio/` (carteras vivas) y `investment/laboratorio-carteras/` (diseños a estudio) viven
además los documentos de cartera (`portfolio-snapshot`,
`portfolio-diagnosis`, `portfolio-analysis`, `portfolio-proposal`, `portfolio-research`,
`portfolio-alternative`): cruzan las fuentes con las posiciones reales y caducan con la cartera, por eso
no están en `reports/`. Los dos últimos son anexos de investigación: o se adoptan en la propuesta y se
borran, o se descartan.

**Regla:** un dato se escribe una vez. El acta recoge el hecho y la síntesis lo interpreta, pero
no lo repite. Si dos documentos dicen lo mismo, sobra uno.

## Comandos

```bash
# transcripción de un vídeo suelto (siempre con --out)
uv run --project ytpipe ytpipe fetch <url> --out finance/videos/<fuente> --no-open

# webinars de MyInvestor
python3 tools/myinvestor_webinars.py list        # TSV: id, título, post
python3 tools/myinvestor_webinars.py pendientes  # solo los que faltan por ingerir
python3 tools/myinvestor_webinars.py catalogo    # reescribe finance/videos/myinvestor-webinars/catalogo.md

# charlas de AI Engineer (NYC 2026 y Code Summit 2026)
python3 tools/aie_talks.py list                  # TSV: id, fecha, evento, título
python3 tools/aie_talks.py pendientes            # solo las que faltan por ingerir
python3 tools/aie_talks.py catalogo              # reescribe ai/ai-engineer/catalogo.md

# qué falta por ingerir, sin descargar (canal + webinars + charlas de IA)
python3 tools/nuevos.py
python3 tools/nuevos.py --json

# catálogo de fondos de MyInvestor por MCP (fichas, TER, allocations, backtest)
python3 tools/myinvestor_mcp.py tools                       # herramientas disponibles
python3 tools/myinvestor_mcp.py ficha IE00B03HD191          # ficha completa por ISIN
python3 tools/myinvestor_mcp.py buscar "vanguard" --max-ter 0.2
python3 tools/myinvestor_mcp.py backtest 65:IE00B03HD191 10:IE0031786696 10:IE00B42W4L06 15:IE00BH65QP47

# índice del repositorio
python3 tools/build_index.py

# definición de hecho: contenido (rápido) y además git
python3 tools/verify.py
python3 tools/verify.py --git     # exige árbol limpio y nada sin subir
```

No descargar en paralelo: YouTube responde con HTTP 429.
