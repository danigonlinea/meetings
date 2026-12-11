# Scripts de comprobación de la guía

Usa [comprobar.py](comprobar.py) con Python 3 para calcular una regla de la guía.
El resultado incluye el enlace a la regla, los supuestos y el dato que falta si la
comprobación queda pendiente. El [script de exposición](exposicion.py) recibe un CSV.

## Consultar una empresa por ticker

El comando `empresa` consulta Yahoo Finance con `yfinance`. Usa el símbolo
de la clase que quieres estudiar, por ejemplo `AAPL` o `GRF.MC`. El comando
requiere conexión y la dependencia opcional. Para instalarla en un entorno
aislado y hacer la consulta desde la raíz del repositorio:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install yfinance==1.8.0
.venv/bin/python finance/conocimiento/scripts/comprobar.py empresa GRF.MC
```

| Bloque | Datos devueltos |
| --- | --- |
| Cotización | Precio de sesión regular con hora UTC, moneda, mercado y capitalización cuando estén disponibles. |
| Ratios de Yahoo | Precio/valor en libros (P/B), valor en libros por acción, PER, EV/EBITDA y EBITDA de los últimos doce meses. |
| Balance | Deuda total, caja, deuda neta del proveedor y patrimonio. El comando distingue el balance anual del último balance trimestral si es posterior. Calcula también deuda total menos caja y equivalentes. |
| Resultados y flujos anuales | Ingresos, resultado operativo, beneficio, EBITDA, caja operativa, capex y flujo libre cuando Yahoo los publica. El EBITDA anual aproximado usa resultado operativo más depreciación y amortización de flujos del mismo ejercicio. |

Los importes tienen la moneda declarada para su bloque. Yahoo puede presentar
la fecha de un periodo al cierre del mes y omitir campos según la empresa.
Comprueba el cierre fiscal, la definición de deuda y los ajustes de EBITDA
contra las cuentas originales. Distingue la deuda menos caja calculada de la
deuda neta que reporta el proveedor. En ocasiones difieren. [Documentación de
yfinance](https://ranaroussi.github.io/yfinance/reference/yfinance.stock.html) ·
[Relaciones con inversores de Grifols](https://www.grifols.com/en/investors) ·
[SEC, datos de las cuentas presentadas](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)

Añade `--plantilla` para generar la ficha JSON de `caja-deuda` con el ticker, el
periodo del balance, la fuente y la deuda total. Completa la caja efectivamente
disponible, el EBITDA que uses para normalizar, la caja prevista y los
vencimientos antes de pasarla a `activo`. La cifra de deuda de Yahoo se puede
sustituir por la medida de deuda financiera que hayas contrastado.

```bash
.venv/bin/python finance/conocimiento/scripts/comprobar.py empresa GRF.MC --plantilla
```

## Consultar un fondo por ISIN

Ejecuta desde la raíz del repositorio. El primer ejemplo muestra el TER de la
clase exacta, su coste anual estimado para el importe indicado y la comparación
con un límite que tú eliges.

```bash
python3 finance/conocimiento/scripts/comprobar.py fondo IE00B03HD191 --importe 10000 --max-ter 0.20
python3 finance/conocimiento/scripts/comprobar.py fondo IE00B03HD191 --comparar IE0031786696
```

El comando consulta la [captura local de MyInvestor](../../../investment/fondos-myinvestor/listado-app/fondos.json)
y devuelve su fecha. Para evaluar el coste de sustituir un fondo añade
`--importe` y `--coste-cambio`. La comparación señala las diferencias visibles
de categoría, divisa y gestión. Confirma la equivalencia del mandato, la
cobertura, la distribución y los costes vigentes en la documentación de cada
clase. El segundo ejemplo compara fondos de categorías distintas para mostrar
esta comprobación.

## Aplicar una regla a un activo

Lista las reglas disponibles y genera un objeto JSON con las entradas de la que
quieras probar. Rellénalo con datos de la ficha, las cuentas, el libro de órdenes
o el escenario y pásalo a `regla`. Con `-` puedes pegar el JSON por entrada estándar.

```bash
python3 finance/conocimiento/scripts/comprobar.py reglas
python3 finance/conocimiento/scripts/comprobar.py plantilla duracion
python3 finance/conocimiento/scripts/comprobar.py regla duracion - <<'JSON'
{"duracion_tipos": 6, "tipos_pb": 0, "duracion_credito": 6, "diferencial_pb": 300}
JSON
```

Con los supuestos del [ejercicio de Ábaco](../casos.md#una-tir-más-alta-puede-venir-de-una-caída-de-precio),
la estimación lineal de precio es **−18 %**. Si cambian tipos y diferencial en un
mismo escenario, el script calcula ambos efectos. Indica las duraciones que
corresponden a cada uno.

Para guardar y repetir varias comprobaciones, usa `activo ficha.json`. En
`comprobaciones`, cada clave es una regla y cada valor contiene su propia
entrada. La ficha admite `activo`, `fecha` y `fuente` para dejar constancia
de los datos. Esta ficha de ejemplo contiene el escenario de Ábaco.

```json
{
  "activo": "Bono del ejercicio de Ábaco",
  "fuente": "finance/conocimiento/casos.md",
  "comprobaciones": {
    "duracion": {
      "duracion_tipos": 6,
      "tipos_pb": 0,
      "duracion_credito": 6,
      "diferencial_pb": 300
    }
  }
}
```

| Regla | Entrada principal | Qué calcula |
| --- | --- | --- |
| `ter` | TER de la clase, importe y límite opcionales | Coste anual a patrimonio constante y comparación con el límite. |
| `cambio-fondo` | Dos TER, capital y coste total de cambiar | Ahorro anual y plazo aproximado de recuperación del coste. |
| `concentracion` | Pesos consolidados del 100 % del patrimonio y número de posiciones | Peso conjunto de las mayores exposiciones. |
| `replica` | Retornos del fondo y del índice con las mismas fechas y frecuencia | Diferencia acumulada y dispersión por periodo. Con `periodos_por_anio`, tracking error anualizado. |
| `resultados` | Retornos del activo y su referencia en fechas comunes | Retorno acumulado, exceso y máxima caída observada en los cierres. |
| `caja-deuda` | Deuda, caja accesible, EBITDA normalizado, caja prevista y vencimientos | Deuda neta, deuda neta sobre EBITDA si es positivo y saldo antes de refinanciar. |
| `duracion` | Duración de tipos y de crédito, movimientos en puntos básicos | Variación aproximada de precio, separando tipos y diferencial. |
| `valor-accion` | Precio, BPA sostenible positivo y PER de tres escenarios | Valor estimado, recorrido y descuento central. |
| `retorno` | Desembolso, salida, cobros, costes e impuestos | Retorno total neto y diferencia contra la alternativa, si se aporta. |
| `orden` | Puntas y niveles del lado que consume la orden, tamaño, costes y límite opcional | Horquilla, precio medio visible y títulos pendientes. |
| `alquiler` | Coste de compra, capital, alquiler cobrado, gastos, cuota y principal | Renta operativa, caja y retorno sobre capital antes de impuestos. |
| `pignoracion` | Deuda, garantía elegible, caída de la garantía y máximo contractual | LTV tras la caída y cuánto habría que amortizar o aportar. |
| `call` | Strike, prima por unidad, multiplicador y precio al vencimiento | Punto de equilibrio y resultado antes de costes. |

Introduce los porcentajes como números JSON, por ejemplo `0.18` para el
`0,18 %`. Usa punto decimal, una moneda común para los importes de cada regla y
`null` cuando un dato falte. Los resultados decimales se devuelven como texto
para conservar precisión. El código de salida es `0` si hay cálculo, `1`
si faltan datos y `2` si hay una entrada inválida. Una ficha con varias reglas
devuelve todos los resultados y el código más alto.

Usa el resultado para completar la [ficha de decisión](../guia-aprendizaje-inversor.md#ficha-de-decisión).
La solvencia futura, la calidad de la tesis y la fiscalidad aplicable requieren
contrastar los documentos del caso. Las fuentes técnicas de las reglas incluyen
el cálculo del [coste de fondos y ETF](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/mutual-fund-and-etf-fees-and-expenses-investor-bulletin),
la [dispersión de réplica](https://fund-docs.vanguard.com/etf-prospectus-en.pdf#page=39)
y el [equilibrio de una call comprada](https://www.optionseducation.org/strategies/all-strategies/long-call).

| Comprobación | Script | Enseñanza |
| --- | --- | --- |
| Medir cuánto cambia el peso de un país, sector o empresa en la cartera | [exposicion.py](exposicion.py) | [Carteras y diversificación](../carteras.md#construcción) · [Ejemplo del 70 % al 85 %](../casos.md#dos-fondos-distintos-pueden-aumentar-la-misma-exposición) |

## Comparar una exposición

Desde la raíz del repositorio, ejecuta el ejercicio de exposición a EE. UU.

```bash
python3 finance/conocimiento/scripts/exposicion.py finance/conocimiento/scripts/solapamiento-ejemplo.csv
```

El resultado esperado es **70 % antes**, **85 % después** y **15 puntos porcentuales**
de aumento. Los porcentajes son los del ejercicio fechado.

Para comprobar tu caso, prepara un CSV con la misma cabecera. Incluye una fila por
posición e indica su peso antes y después y qué porcentaje de ella está expuesto al
país, sector o empresa que estás midiendo. Usa ese mismo objetivo en todas las filas
y conserva la fecha y la fuente de las cifras junto al CSV. Ambos conjuntos de pesos
deben sumar 100 %. Para una posición que entra o sale, pon `0` en el peso correspondiente.

Introduce porcentajes sin el signo `%` y usa punto decimal (o coma entre comillas).
Si la exposición se desconoce, deja la última celda vacía. Usa `0` cuando sepas que
la posición carece de exposición al objetivo. Si defines un máximo de exposición,
pásalo con `--limite`.

El código de salida es `0` si hay un cálculo, `1` si falta la exposición de una
posición con peso y `2` si la entrada es inválida.
