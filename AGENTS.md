# AGENTS.md

Enrutado para agentes. `finance/` reúne fuentes y conocimiento financiero, `investment/`
reúne inversión aplicada y `ai/` reúne fuentes, análisis y referencias de IA.

**Orden de lectura: este archivo → `INDEX.md` → el artefacto concreto.** Si el tema es la
cartera viva, añade `investment/portfolio/README.md` como cuarto paso; si es un diseño a estudio,
`investment/laboratorio-carteras/README.md`.

## 1. Enrutado

| Pregunta del usuario | Ruta | Empezar por |
| --- | --- | --- |
| Su cartera, rebalanceo, traspasos, "¿qué hago con mi dinero?" | `investment/portfolio/` | El `README.md` de la carpeta y luego `cartera-actual.md` → `propuesta-actual.md` |
| Cartera de MyInvestor (manual + Rock) | `investment/portfolio/cartera-myinvestor/` | `cartera-actual.md` |
| Cartera de Renta 4 Banco | `investment/portfolio/cartera-renta4/` | `cartera-actual.md` para la foto, `../cartera-renta4-propuesta-deepseek/propuesta-actual.md` para la propuesta elegida |
| La propuesta final de su cartera de MyInvestor (Opción A), "¿ejecuto lo que decidí?" | `investment/portfolio/cartera-myinvestor-propuesta/` | `propuesta-actual.md` |
| "¿Y las otras 25 propuestas / por qué se descartó esta?" | `investment/laboratorio-carteras/` | Su `README.md` → carpeta del diseño → `auditoria-ranking.md` si es del contenedor final |
| Cobertura EUR Hedged, euro barato o caro, cambio de clase por divisa | `.agents/skills/cobertura-divisa/SKILL.md` | `finance/conocimiento/cobertura-divisa.md` → fondo y cartera objetivo |
| Un fondo, ETF o acción que tiene o le han recomendado | `investment/portfolio/` | Su ficha en el `cartera-actual.md` de la carpeta que lo tenga, luego los `summary.md` que lo nombran |
| Macro, tipos, inflación, renta fija, mercados | `finance/videos/la-pizarra-de-andres/` | `summary.md` más reciente del tema |
| Aprender a evaluar fondos, ETF, carteras o empresas | `finance/conocimiento/README.md` | Método general → comprobaciones del instrumento → ejercicios y fuentes |
| Analizar una cotizada y decidir si la comprarías al precio actual | `.agents/skills/analiza-empresa/SKILL.md` | Guía de aprendizaje → cuentas y precio fechado → veredicto razonado |
| Gestoras, entrevistas, "qué dice MyInvestor" | `finance/videos/myinvestor-webinars/` | `catalogo.md` → carpeta del webinar → `summary.md` |
| Visión consolidada o discrepancias entre vídeos | `investment/reports/` | `informe-canal-*`, `informe-semanal-*` y `sintesis-inversor-*` |
| Agentes de IA, LLMs, Claude | `ai/dev-docs-explained/` | `summary.md` del vídeo |
| Charlas de AI Engineer (NYC, Code Summit), agentes de código, evals | `ai/ai-engineer/` | `catalogo.md` → carpeta de la charla → `summary.md` |
| Nombres y términos de finanzas | `finance/reference/` | `glossary.md` para nombres, `glossary-technical.md` para términos |
| Nombres y términos de IA | `ai/reference/` | `glossary.md` para nombres, `glossary-technical.md` para términos |
| Revisión trimestral de la cartera, "¿toca cambiar el % de RV?" | `investment/portfolio/` | Skill `revision-cartera` → propuesta vigente de la cuenta |

Las dos carteras reales (MyInvestor, con la foto en una carpeta y su propuesta final en otra, y Renta 4)
son independientes entre sí, y los 25 diseños del laboratorio no son carteras reales: no se suman, ni se
comparan, ni se rebalancea una contra otra.

Si la pregunta cruza finanzas e IA (p. ej. "¿la burbuja de la IA afecta a mi cartera?"),
responde desde la cartera en `investment/` y usa `finance/` y `ai/` como fuentes.

Cada vídeo o reunión es una carpeta `YYYY-MM-DD-<slug>/`. Conserva intactos `transcript.json`
y la transcripción `.txt`. En `summary.md` selecciona lo relevante y anota errores de reconocimiento.
Una transcripción pegada en el chat puede dejar solo `summary.md`.
Nombres de carpeta, frontmatter YAML y comandos: `README.md`.

## 2. Reglas que no se negocian

- **`git pull --rebase` antes de editar.** El agente cloud commitea en `main`. Para revisiones
  de solo lectura, sigue la comprobación de la sección 5.
- **Ninguna cifra sin respaldo** en la transcripción. Sin dato del hablante, el criterio va sin número.
- **Ninguna atribución inventada**: sin etiquetas de hablante, marca `inferida` o `no atribuible con certeza`. Usa los criterios de atribución del glosario de la categoría, en `finance/reference/` o `ai/reference/`.
- **Una mención no es una recomendación**: `recomienda` exige cita literal; si el hablante vende el producto, `(lo comercializa)` en la misma fila.
- **Hedges y magnitudes se conservan** ("si no me equivoco", `trillion` = billón).
- Cada tip pertenece a su hablante: el agente no da consejo financiero.
- Tras crear, mover o borrar artefactos: `python3 tools/build_index.py`.

## 3. Skills

- `ingest-meeting` — llega una transcripción y falta `summary.md`. Define las secciones del resumen.
- `ingest-channel` — "los últimos N vídeos de un canal" o un informe de canal.
- `ingest-webinars` — webinars o entrevistas de MyInvestor (lista el catálogo y salta lo ya ingerido).
- `ingest-charlas-ia` — charlas de AI Engineer (NYC 2026, Code Summit 2026): el catálogo manda
  qué falta, y el resumen es técnico, no de inversión.
- `cobertura-divisa` — evalúa clases ordinarias y cubiertas al diseñar, revisar o preparar órdenes con exposición material a moneda. Aplica la lección de Andrés sobre EUR/USD a la cartera de destino.
- `revision-cartera` — revisión trimestral: revisa cada cartera contra sus propios criterios y
  escribe la revisión; no puntúa señales y no decide el % de RV.
- `informe-semanal` — la pasada semanal del agente cloud: descubre, ingiere, escribe el informe con
  candidatos y sube. No pregunta nada.
- `cribado-acciones` — barre el universo global de acciones sin dividendo (`dividendo = 0` verificado
  en dos fuentes) y devuelve la tabla con nivel A/B dentro de `propuesta-acciones.md`.
- `cartera-andres` — actualiza, consulta y analiza la cartera personal de Andrés
  (`investment/laboratorio-carteras/cartera-de-andres/`) al ingerir un vídeo de resultados mensuales.
- `analiza-empresa` — aplica la guía del inversor a una cotizada y documenta un veredicto al precio comprobado.

Las skills de ingesta guardan las reuniones en `finance/videos/<fuente>/YYYY-MM-DD-<slug>/`
o `ai/<fuente>/YYYY-MM-DD-<slug>/` y usan `ingest-meeting` para resumirlas.

## 4. Más detalle

| Archivo | Contiene |
| --- | --- |
| `README.md` | Mapa completo, convenciones de nombres, frontmatter, comandos |
| `INDEX.md` | Artefactos indexados, con ruta, tipo, categoría, fecha, título y tags |
| `investment/fondos-myinvestor/README.md` | Catálogo de fichas de fondos, fuera de `INDEX.md` |
| `investment/portfolio/README.md` | Las dos carteras reales y sus reglas; cada subcarpeta tiene su propio `README.md` |
| `investment/laboratorio-carteras/README.md` | Las 25 propuestas a estudio y la cartera de un tercero; ninguna se ejecuta ni se consolida |
| `ytpipe/README.md` | Formato de `transcript.json` y opciones del CLI |

## 5. Definición de hecho

Para cambios en archivos versionados, ejecuta en este orden:

```bash
git pull --rebase                # 0. sincroniza con el cloud antes de nada
python3 tools/build_index.py     # 1. índice regenerado
python3 tools/verify.py          # 2. contenido válido (carpetas, resúmenes, frontmatter, catálogo)
git add -A && git commit -m "…"  # 3. commit en imperativo
git push                         # 4. subido
python3 tools/verify.py --git    # árbol limpio y publicación verificable
```

- Si `verify.py` da error, **no se sube**: se arregla o se deja escrito qué falta.
- Los avisos (⚠️) no bloquean: un `summary.md` sin `transcript.json` es una transcripción pegada.
- `INDEX.md` y `catalogo.md` son generados: nunca se resuelven a mano, se regeneran.

Para una revisión de solo lectura, compara `git rev-parse HEAD` con
`git ls-remote origin refs/heads/main` y ejecuta `GIT_OPTIONAL_LOCKS=0 python3 -B tools/verify.py`.
Reporta si las revisiones difieren o si falla alguna comprobación.

## 6. Reparto local / agente cloud

El agente cloud corre 24/7 sobre estos repositorios; esta máquina hace lo que necesita
credenciales, dispositivo o juicio del dueño.

| Trabajo | Dónde | Motivo |
| --- | --- | --- |
| Ingesta, resúmenes, base de conocimiento, informes de canal e `INDEX.md` | **Cloud** | Conserva las transcripciones originales. Actualiza los derivados según `ingest-meeting` |
| Código de `brisadeconil`, `tinytasste`, `food-recipes-database` | **Cloud** (rama + PR) | El merge a `main` se queda en local |
| Firma Android, Play Console, keystore, emulador, Firebase SA | **Local** | Credenciales y hardware |
| Revisión de cartera y órdenes | **Local** | MCP de datos + decisión del dueño |
| Merge a `main` de repos de código | **Local** | Gate humano |

**Excepción de este repositorio:** es datos y documentación, no código desplegable, así que el
agente cloud **empuja directo a `main`**. El resto de repos van por rama y PR.

### Pasada semanal (agente cloud)

El procedimiento completo está en `.agents/skills/informe-semanal/SKILL.md`: sincronizar, descubrir
con `python3 tools/nuevos.py`, ingerir 1-3 piezas en serie, resumir, completar fichas, comparar con
la cartera, escribir el informe, verificar y subir. No se duplica aquí.

Identidades de las fuentes:

| Fuente | Identificador |
| --- | --- |
| La Pizarra de Andrés (la que se ingiere) | canal `UCEXbEm8RUvRkKUEo2RjKd9w` |
| La Pizarra de Andrés Live | canal `UCDpE0dCtPTJZKAr8psiAHQw` — **no se ingiere** |
| MyInvestor | `https://blog.myinvestor.es/escuelamyinvestor/webinars/` |
| AI Engineer — NYC 2026 | canal `UCLKPca3kwwd-B59HNr-_lvA`; playlists `PLLKkCXQeuCis` (completa), `PLVanfCmVOgIg` (charlas online), `PLPrARbQ6iscE` (talleres) |
| AI Engineer — Code Summit 2026 | mismo canal; playlists `PLZUQJ1aon-40` (completa) y `PLbhiZl98JSQI` (charlas online) |

Las charlas de AI Engineer viven en `ai/ai-engineer/catalogo.md` y son **backlog**: `nuevos.py`
informa del total pendiente y de las tres más recientes, pero la pasada semanal no las ingiere
salvo encargo del dueño. Para una ingesta de IA, usa el catálogo y descarga solo las charlas del encargo.

El informe semanal usa como única referencia de cartera
`investment/portfolio/cartera-myinvestor/cartera-actual.md`, en solo lectura. La revisión de cartera,
los cambios y las órdenes quedan en local. El merge a `main` en repos de código queda en local.
Una pieza sin subtítulos se salta y se reporta, no se resume de memoria.

### Entrega del informe

Sin canal de mensajería configurado, un cron del cloud corre en silencio. Hoy no hay ninguno
conectado: el informe queda en `investment/reports/` y la sesión del agente se lee en la app de Hermes.
Para recibirlo como mensaje hay que conectar Telegram (o Slack) en esa instancia; entonces la skill
`informe-semanal` envía el resumen de 5 líneas.

## 7. Cuándo una señal de cartera obliga a revisar

Al proponer una cartera o preparar un cambio de clase u orden material, consulta las páginas
temáticas aplicables en `finance/conocimiento/` y las novedades desde la decisión anterior.
Registra en la propuesta o revisión qué criterio cambió la comparación, cómo se aplicó y
qué falta por confirmar. Antes de fijar el ISIN de destino con exposición material a
moneda, aplica `cobertura-divisa`. Una lección recién publicada puede aplicar al destino
aunque el informe semanal solo examine la foto de cartera.

La decisión sobre el % de RV es siempre del dueño. La skill `revision-cartera` enlaza
las reglas de revisión de la propuesta vigente de cada cuenta.
