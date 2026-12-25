---
title: "Cartera: MyInvestor (foto + propuesta final) y Renta 4"
date: 2026-11-26
type: reference
category: finance
tags: [cartera, indice, myinvestor, renta4, cartera-myinvestor-propuesta, laboratorio-carteras]
status: living
---
# Cartera: MyInvestor (foto + propuesta final) y Renta 4

Dos patrimonios reales, separados y con foto y propuesta propias. **No se consolidan**: ninguna cifra de
una carpeta se suma, se compara ni se rebalancea contra la otra. Si algún día se quiere la vista conjunta,
se escribe en un documento aparte con su propia fecha.

La cartera de MyInvestor ocupa **dos carpetas**: `cartera-myinvestor/` guarda la **foto** de lo que hay
(saldos, 18 fondos, Rock) y `cartera-myinvestor-propuesta/` la **propuesta final**, la Opción A elegida el
26/11/2026. Renta 4 vive en `cartera-renta4/` (foto y propuestas) y en
`cartera-renta4-propuesta-deepseek/`, una hoja independiente sobre la misma cuenta y otro criterio.

Los otros **veinticinco diseños** (las dos familias de cinco, el contenedor de estudio entre el 30 % y el
45 % de indexado, la cartera de referencia a los 40) y la cartera de un tercero están en
[`investment/laboratorio-carteras/`](../laboratorio-carteras/README.md): se estudian y se comparan, no se
ejecutan y no entran en ninguna cifra de esta carpeta.

| Carpeta | Qué es | Documentos |
| --- | --- | --- |
| `cartera-myinvestor/` | **La foto.** 100.000 € = 90.000 € invertibles (60.000 € manuales + 30.000 € de Rock) + 10.000 € de colchón, a 30/10/2026 | `cartera-actual.md` (inventario de los 18 fondos, con ISIN, TER, TIR y duración) + `README.md` de mapa |
| `cartera-myinvestor-propuesta/` | **La propuesta final de esa cartera (actualizada 25/12/2026 sobre la Opción A).** Reparte los 100.000 € libres y deja intocables los 10.000 € de `Groupama` (`110.000 €` totales), 15 años (2026 → 2041): 7 fondos objetivo, `65 %` indexado regional, `10 %` Goldman Sachs, `10 %` Ardtur y `15 %` Cobas Renta FI. Groupama puede servir de puente para capital invertible registrado aparte del colchón. Todas las órdenes de migración constan como realizadas según el titular (25/12/2026); solo quedan pendientes la suscripción de ajuste en efectivo a World (prevista para la próxima semana, sujeta a revisión de `cobertura-divisa`) y el registro de los importes liquidados reales | `README.md` de mapa + `propuesta-actual.md` (la cartera entera) + `propuesta-multimotor-sin-solape.md` (alternativa de 8 fondos a estudio) + `propuesta-neon-deepseek.md` (alternativa de 10 fondos, sin auditar) |
| `cartera-renta4/` | 34.769,20 € en cuatro fondos, cuenta de Renta 4 Banco. **La hoja operativa está en `cartera-renta4-propuesta-deepseek/` (85/15, elegida el 27/11/2026)**; las de esta carpeta son historial y alternativas no elegidas | `cartera-actual.md` (foto 02/11/2026) + `propuesta-2026-11-02.md` (historial) + `propuesta-actual.md` (21/11/2026, 50 % RV; superada) + `propuesta-80-20.md` (80/20 del 26/11; no elegida) + `propuesta-neon.md` (84/16 del 27/11; no elegida) |
| `cartera-renta4-propuesta-deepseek/` | ✅ **Propuesta elegida y cerrada (27/11/2026) para la cuenta de Renta 4; sin órdenes lanzadas**: 85/15 en cinco fondos, núcleo MSCI World + emergentes + Robeco value + Kaizen 10 % + 8 % de pólvora seca; RV 85,35 %, **215,82 €/año (0,621 %)**, caída −11.978 € y 5,46 % neto | `README.md` de mapa + `propuesta-actual.md` (intro para no técnicos, tabla de fondos y de las 6 órdenes, resumen) + `auditoria-cero-solape.md` (frente a las versiones 81/19 y 84/16) + `verificacion-finect.md` (disponibilidad y comisiones en R4, ISIN a ISIN) |

Las acciones individuales son un **bloque de riesgo aparte** del titular: no forman parte de ninguna de
las dos carteras, no entran en su look-through y no se rebalancean contra ellas. Su documento de trabajo
(`propuesta-acciones.md`, 04/11/2026) se retiró el 26/11/2026 y sigue en el historial de git.

## Reglas
- **Un dato, un sitio.** En las carteras con dinero real los saldos viven en su `cartera-actual.md` y las
  decisiones en su `propuesta-actual.md`. En MyInvestor, además, **la foto y la propuesta están en
  carpetas distintas**: el saldo no se copia en la propuesta y la propuesta no se copia en la foto. Las
  carteras del laboratorio no tienen foto: nacen de cero y un solo documento es la cartera entera.
- **Cada cuenta sigue su propio plan.** Un movimiento entre cuentas requiere una decisión
  documentada en ambas propuestas.
- Cada carpeta ejecuta mediante **traspaso elegible entre fondos**, con diferimiento del IRPF.
  Comprueba que se cumplen los requisitos aunque intervengan dos comercializadoras.
  [Fiscalidad de fondos](../../finance/conocimiento/fiscalidad-y-jubilacion.md#fiscalidad-y-elección-de-vehículo).
- Nada se mueve sin verificar antes la clase del fondo y su coste real en la plataforma.
- **Solo clases de acumulación.** Ningún fondo, ETF **ni acción** que reparta dividendos entra en la
  cartera: al buscar vehículos nuevos se filtra `distributing = 0` en la ficha y se descarta el que
  reparta, aunque sea la clase más barata o la única disponible. En un fondo se busca la clase «Acc»; en
  un ETF, la que acumula; en una acción, que no retribuya al accionista. En acciones extranjeras hay
  además retención en origen, así que el coste real de un dividendo es doble. Aplica a búsquedas futuras
  y es motivo de descarte escrito, no criterio implícito.

## Revisión
- Cada cartera se revisa **contra sus propios criterios**, no contra un medidor común: las carteras son
  independientes entre sí y lo que las distingue es el criterio que siguen (horizonte, necesidad de
  liquidez, tolerancia a la caída, coste, estilo).
- El % de renta variable no se puntúa: es una decisión del dueño que se cambia con argumentos, no con una
  suma de señales. El razonamiento con el que se fija el % va escrito en la propuesta vigente de cada
  cartera; los criterios anteriores (el 55 % de MyInvestor del 04/11/2026 y el 38,3 % de indexado del
  18/11) se conservan como historia en el historial de git.
- La revisión trimestral se escribe con la skill `revision-cartera` y se guarda como
  `revision-YYYY-QN.md` en esta carpeta.

## Estado a 26/11/2026

- **MyInvestor (foto 30/10/2026 y solicitud de salida de Rock cursada).**
  `cartera-myinvestor/cartera-actual.md` para lo que existe y
  `cartera-myinvestor-propuesta/propuesta-actual.md` para la decisión. La foto: 100.000 € = 10.000 € de
  colchón en `Groupama` + 90.000 € invertibles (60.000 € manuales y 30.000 € en Rock), con el inventario
  de los 18 fondos. La propuesta vigente fija **7 fondos** con un mínimo objetivo de **10.000 €**
  por línea, incluidos 15.000 € en Cobas Renta FI y 10.000 € en cada fondo activo, Goldman Sachs y Ardtur. La salida de Rock
  y las órdenes manuales cursadas figuran en el
  [plan de ejecución vigente](cartera-myinvestor-propuesta/propuesta-actual.md#5-plan-de-ejecución-desde-cartera-actualmd). Frente a las otras cinco propuestas del ranking: `#1` en coste, desconcentración y
  acumulado —auditoría en
  [`../laboratorio-carteras/cartera-ai-definitiva-final/auditoria-ranking.md`](../laboratorio-carteras/cartera-ai-definitiva-final/auditoria-ranking.md).
  Pendientes: confirmar las liquidaciones antes de retomar los traspasos, gastos mensuales reales para dimensionar el colchón, la
  comisión de suscripción en pantalla y validar el acceso ómnibus a `iShares Developed World S` (mínimo de
  folleto `200 M€`).

- **Renta 4 — decisión (27/11/2026):** la cuenta se ejecuta con la **85/15** de
  `cartera-renta4-propuesta-deepseek/`: **85,35 % de RV en cinco fondos** —Fidelity MSCI World 52 %,
  Vanguard Emergentes 12 %, Robeco BP 18 %, Kaizen 10 % y Renta 4 6 Meses 8 %— con **215,82 €/año
  (0,621 %)**, caída **−11.978 €** y **5,46 % neto**. **Diseño cerrado; sin órdenes lanzadas.** Pendiente
  solo de ejecución: el mínimo real de `IE0031786696` en R4 y la suscripción de AXA.
- **Renta 4 — historial y alternativas no elegidas:** la 21/11 (`propuesta-actual.md`, 50 % de RV,
  393,02 €/año), la 80/20 (`propuesta-80-20.md`, 80,48 %, 297,97 €/año) y la **84/16**
  (`propuesta-neon.md`, 83,79 %, 224,03 €/año). La 84/16 fue la más cercana: quedó **−8,21 €/año y
  −1,97 pp de RV** por detrás de la elegida; la 81/19 con Amundi quedó −30,69 €/año y −4,82 pp por detrás
  (auditoría en `cartera-renta4-propuesta-deepseek/auditoria-cero-solape.md`).
