# Base de datos de fondos MyInvestor

Dos capas sobre las mismas carpetas de clase (`<clase>/<ISIN>.md`):

- **Fichas MCP:** del catálogo MCP, solo acumulación. Volcado **detenido** (ver abajo).
- **Fichas del listado de la app:** los 1.980 fondos de `listado-app/`, con datos web
  (quefondos, Finect) y política de dividendos investigada por fondo. El listado está cubierto. Fuera del listado hay fichas MCP y una [ficha de Cobas International P](rv-global/LU1598719752.md) añadida después desde la app.

> **Estado del volcado MCP: PARCIAL Y DETENIDO (2026-11-19).** 205 fichas de 2.197. El volcado se detuvo al
> alcanzar el límite de uso del MCP: sus [términos](https://mcp.myinvestor.es/terms) prohíben
> el acceso automatizado, la extracción sistemática del catálogo y la construcción de bases de
> datos derivadas, y eludir los límites (p. ej. repartiendo lotes en el tiempo) también está
> prohibido. El titular decidió conservar y versionar estas fichas como referencia personal
> asumiendo ese riesgo. **No reanudar el volcado automatizado** (`lote`, cron, scripts) sin
> permiso expreso de MyInvestor/GPTadvisor (info@gptadvisor.com). El uso conversacional puntual
> del MCP en las revisiones de cartera sigue siendo el uso tolerado.

El volcado histórico incluye fichas de fondos del catálogo MCP de MyInvestor (`mcp.myinvestor.es`)
que **no reparten dividendos**: clase de acumulación (`distributing=false`).
Los que distribuyen cupones o dividendos quedan excluidos por regla del titular.

- **Una ficha por fondo:** `<clase>/<ISIN>.md` — qué es y para qué sirve, composición
  (asignación, top sectores/regiones, detalle de renta fija), para qué vale en una
  cartera (texto orientativo, no recomendación), comisiones (TER, gestión, éxito,
  mínimos), rentabilidad (YTD, 1A/3A/5A y años naturales), volatilidad, SRRI, NAV,
  operativa y pegas detectadas en la ficha.
- **Índice histórico del MCP:** [`catalogo.md`](catalogo.md), generado a partir de los ISIN
  del volcado y ordenado por clase y TER. Para el listado de la app, consulta
  [su propio catálogo](listado-app/catalogo.md).
- **Índice Top 5 Estrellas:** [`FIVE-STARS.md`](FIVE-STARS.md), clasificación complementaria de
  los 111 fondos con calificación 5 ★ de MyInvestor (corte 08/12/2026), con enlace directo a
  las 94 fichas ya indexadas en disco (sin duplicar su contenido) y marca de los 17 pendientes.
- **Progreso del volcado detenido:** `estado.json` conserva la última posición y los ISIN escritos.

## Listado de la app (snapshot)

[`listado-app/`](listado-app/README.md) es la capa del listado de búsqueda de la app,
guardado manualmente por el titular el 2026-11-19 y parseado con
`tools/parsear_listado_myinvestor.py` (`fondos.json` + catálogo por clase). Los 1.980
fondos tienen ficha en la carpeta de clase correspondiente. Consulta el recuento en
`python3 tools/fichas_listado.py estado` y la [plantilla del listado](listado-app/plantilla-ficha.md). Incluye fondos de cualquier política de dividendos; lo
que no se encuentre queda `Pendiente`. No reanuda ni sustituye al volcado MCP detenido.

## Clases

| Carpeta | Contenido |
| --- | --- |
| `monetarios/` | Liquidez y fondo de emergencia |
| `renta-fija/` | Tramo defensivo: gubernamental, corporativo, agregado, inflación |
| `mixtos/` | Bolsa y bonos combinados |
| `rv-global/` | Bolsa mundial (núcleo típico) |
| `rv-usa/` | Bolsa de EE. UU. |
| `rv-europa/` | Bolsa europea |
| `rv-españa/` | Bolsa española (IBEX/nacional); detectada por política, no por categoría |
| `rv-japon/` | Bolsa japonesa |
| `rv-emergentes/` | Bolsa emergente |
| `rv-otros/` | Otras regiones (Asia-Pacífico, Canadá, …) |
| `sectoriales/` | Sectoriales y temáticos (satélites) |
| `alternativos/` | Alternativos, retorno absoluto y market neutral |

Regla de clasificación: tipo de activo declarado; si falta, asignación real
(`alloc_equity`/`alloc_bond`/`alloc_cash`). Dentro de la bolsa: sector → global →
emergentes → EE. UU. → Japón → Europa → otros. La etiqueta «Mixto» no decide el
perfil: la ficha publica el % real de bolsa dentro.

## Comandos

```bash
python3 tools/fichas_listado.py estado     # cobertura del listado y fichas fuera de él
python3 tools/fichas_listado.py comprobar  # comprueba las fichas web
python3 tools/fondos_myinvestor.py estado  # progreso histórico del volcado MCP
python3 tools/fondos_myinvestor.py catalogo  # regenera el índice histórico del MCP
```

## Fuente y límites

Datos del catálogo MCP de MyInvestor en la fecha que figura en cada ficha.
Rentabilidades pasadas no garantizan futuras. El TER puede venir `null` o por
debajo de la comisión de gestión: la ficha lo marca como pega, no como coste
verificado. Este directorio es material de referencia, no consejo de inversión.
