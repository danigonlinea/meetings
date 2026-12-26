---
title: "Cartera MyInvestor — propuesta final: cómo funciona esta carpeta"
date: 2026-11-26
type: reference
category: finance
tags: [cartera, cartera-myinvestor-propuesta, opcion-a, myinvestor, indice, proceso]
status: living
---
# Cartera MyInvestor — propuesta final: cómo funciona esta carpeta

**La propuesta final de la cartera de MyInvestor**, elegida por el titular el **26/11/2026**: la
**Opción A** del ranking forense del laboratorio, la mejor puntuada de seis (`8,71 / 10`).
Reparte los `100.000 €` libres para invertir y deja intocables los `10.000 €` de `Groupama Trésorerie IC`
(`110.000 €` totales), a 15 años vista (2026 → 2041).

Aquí están la [propuesta vigente](propuesta-actual.md) y la [alternativa de 10 fondos](propuesta-neon-deepseek.md). El [anexo Neon original](https://github.com/danigonlinea/meetings/blob/4f20de5cd43b3e31388bc77bb9f329e0096a7ecf/finance/portfolio/cartera-myinvestor-propuesta/propuesta-neon.md) se consulta en su revisión histórica.

La **foto** de lo que hay hoy —saldos, 18 fondos y Rock— sigue en
[`../cartera-myinvestor/cartera-actual.md`](../cartera-myinvestor/cartera-actual.md), y las reglas de esa
carpeta (traspaso y nunca reembolso; Rock se desmonta por el puente monetario) aplican aquí sin cambios.
Aquí se escribe la decisión; allí, lo que existe. Ya no es un diseño paralelo del laboratorio: **es esta
cartera, con su propuesta puesta al día**.

Es independiente de `../cartera-renta4/`: no comparte saldos, ni propuesta, ni cifras.

| Fichero | Rol | ¿Se edita? |
| --- | --- | --- |
| `propuesta-actual.md` | La cartera entera: mandato, 7 fondos con ISIN, bloques, geografía y sectores, coste, caída, esperanza, plan de traspasos, descartes con número y señales | Sí, cuando el titular decida algo |
| `README.md` | Este mapa | Sí, si cambia el rol de la carpeta |
| `propuesta-neon-deepseek.md` | **Alternativa, no vigente:** la tesis de `cartera-ai-neon-2` reducida a **10 fondos** (48 / 37 / 15, `0,718 %` de TER, `84,25 %` de RV, `2022` en `−6,19 %`, `202.294 €` en el test neutro). Escrita por el agente `deepseek` y **sin la auditoría de cinco ejes** | No; es una alternativa congelada |
| [Anexo Neon original](https://github.com/danigonlinea/meetings/blob/4f20de5cd43b3e31388bc77bb9f329e0096a7ecf/finance/portfolio/cartera-myinvestor-propuesta/propuesta-neon.md) | **Anexo:** la Opción A frente a `cartera-ai-neon-2` (la #3 del ranking, la mejor de las activas), con las métricas homogéneas, el punto de cruce en alfa y lo que ninguna de las dos resuelve | No; es un análisis fechado |

## Lo que la define

- **7 fondos objetivo** (mínimo objetivo de `10.000 €` por fondo): `65 %` indexado regional (`35 %` World + `10 %` Europa + `10 %` EM + `10 %` Japón cubierto), `10 %` en Goldman Sachs Global Small CORE, `10 %` en Ardtur y `15 %` en Cobas Renta FI.
- **Monetario de paso, si hace falta:** Groupama Trésorerie IC (`FR0000989626`) para capital invertible registrado aparte de los `10.000 €` del colchón.
- **Salida de Rock por traspaso.** Rock se liquidó en BlackRock y su saldo se traspasó a `iShares Developed World S`. Según el titular (25/12/2026), todas las órdenes de migración ya están realizadas; solo queda pendiente la suscripción de ajuste en efectivo a World. El [plan de ejecución](propuesta-actual.md#5-plan-de-ejecución-desde-cartera-actualmd) recoge el detalle.

## De dónde viene y con qué se compara

- Ranking y auditoría de las seis propuestas: [`../../laboratorio-carteras/cartera-ai-definitiva-final/auditoria-ranking.md`](../../laboratorio-carteras/cartera-ai-definitiva-final/auditoria-ranking.md).
- La finalista que se quedó en el laboratorio: [`option-0.md`](../../laboratorio-carteras/cartera-ai-definitiva-final/option-0.md)
  (`7,81 / 10`, 13 fondos, más activa y más cara).
- La cartera de referencia a los 40 años con índice puro y `92,00 €/año`:
  [`cartera-definitiva-40/100k.md`](../../laboratorio-carteras/cartera-definitiva-40/100k.md).
- Las propuestas anteriores de esta misma cartera —`propuesta-actual.md` (55/45, 04/11),
  `propuesta-pieza.md` (38,3 % de indexado como pieza, 18/11) y `propuesta-70-30.md` (alternativa pasiva,
  19/11)— se retiraron el 26/11/2026 junto con `propuesta-acciones.md`: sus documentos están en el
  historial de git.

## Pendientes

- Ejecutar la suscripción de ajuste en efectivo a `iShares Developed World S` (`IE000ZYRH0Q7`), prevista para la próxima semana, tras confirmar el abono real de `BlackRock → World` y decidir la clase con la revisión de `cobertura-divisa` ya registrada en `propuesta-actual.md` §6.1 (26/12/2026).
- Confirmar y registrar en `propuesta-actual.md` y en una nueva foto de `cartera-actual.md` las fechas e importes liquidados reales de todas las órdenes realizadas (la última foto verificada sigue siendo la del 30/10/2026).
- Gastos mensuales reales para dimensionar el colchón de emergencia (`Groupama`).
