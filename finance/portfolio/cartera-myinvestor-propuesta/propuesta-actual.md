---
title: "Opción A — Cartera AI 82/18 en 7 fondos (100.000 € libres + 10.000 € intocables en Groupama, 15 años): 65 % indexado regional, 20 % activa (SMID + value europeo) y 15 % escudo flotante (0,362 % TER)"
date: 2026-12-08
type: portfolio-proposal
category: finance
tags: [cartera, propuesta, opcion-a, myinvestor, 100k, 110k, 40-anos, 15-anos, 82-18, 7-fondos, indexado-regional, small-caps, value, escudo-flotante, cero-exito, traspasos, cartera-ai-80-20-7-fondos]
status: propuesta
related:
  - finance/portfolio/README.md
  - finance/portfolio/cartera-myinvestor/cartera-actual.md
  - finance/laboratorio-carteras/cartera-definitiva-40/100k.md
  - finance/laboratorio-carteras/cartera-ai-definitiva-final/option-0.md
  - finance/laboratorio-carteras/cartera-ai-definitiva-final/auditoria-ranking.md
  - finance/laboratorio-carteras/cartera-ai-definitivas-estudiar/ranking-deepseek.md
  - finance/laboratorio-carteras/cartera-ai-definitivas-estudiar/ranking-argon.md
---

# Opción A — Cartera AI 82/18 en 7 fondos — 100.000 € libres (+ 10.000 € en Groupama) a 15 años (2026 → 2041)

> **Estado:** **propuesta final de la cartera de MyInvestor** (actualizada el **08/12/2026**, pendiente de
> completar; la solicitud de salida de Rock está registrada). Evolución directa de la **Opción A** del
> ranking forense de
> `laboratorio-carteras/cartera-ai-definitiva-final/` (la #1 de seis) que vive en
> `finance/portfolio/cartera-myinvestor-propuesta/`. La foto de lo que hay hoy —saldos, 18 fondos y
> Rock— sigue en [`../cartera-myinvestor/cartera-actual.md`](../cartera-myinvestor/cartera-actual.md).
>
> **Cambios del 08/12/2026:**
> 1. **Mínimo de `10.000 €` (`10 %`) por fondo:** `Fidelity MSCI Japan Hedged` sube de `8 %` a `10 %` y `Fidelity MSCI Emerging Markets` baja de `12 %` a `10 %`.
> 2. **Un solo fondo en el escudo (`15 %`):** sale `iShares Euro Government Bond D` (`IE00BD0NC037`) y queda `DWS Floating Rate Notes LC` (`LU0034353002`, `15.000 €`) como único fondo líquido/escudo dentro de los `100k` invertibles (los `10.000 €` de `Groupama Trésorerie IC` siguen aparte e intocables).
> 3. **Segundo motor activo complementario (`10 %`):** entra `Ardtur European Focus Fund EUR A ACC` (`IE000267N380`, *deep value* europeo descorrelacionado, `0 %` éxito, `28 %` interno en bonos y caja) financiado con `5.000 €` de `Fidelity MSCI Europe` (`15 % → 10 %`) y `5.000 €` de `DWS FRN` (`20 % → 15 %`).

- **Fecha de actualización:** 08/12/2026 (diseño base: 26/11/2026)
- **Perfil:** Inversor de **40 años** con horizonte de **15 años vista (2026 → 2041, hasta los 55 años)** que prioriza renta variable (`~82 %` real), bajo coste compuesto (`0,362 %` TER, más barata que Cartera Rock al `0,410 %`), desconcentración de EE. UU. y de las 10 megacaps tecnológicas, y sencillez operativa en **7 fondos** con un mínimo estricto de **`10.000 €` por línea**.
- **Estructura patrimonial (`110.000 €` totales en MyInvestor):**
  - **Capital invertible (`100.000,00 €`):** `60.000 €` en los 8 fondos manuales de [`cartera-actual.md`](../cartera-myinvestor/cartera-actual.md) + unos `30.000 €` de `Cartera Rock` por traspaso a World vía `BlackRock ICS Euro Ultra Short Bond Core Acc EUR` + `10.000 €` de liquidez nueva.
  - **Colchón de emergencia aparte e intocable:** `10.000,00 €` en `Groupama Trésorerie IC` (`FR0000989626`), fuera de la cartera invertible.
- **Restricciones cumplidas al 100 %:**
  1. **Solo 7 fondos traspasables de acumulación en EUR** (`politica: acumulacion` / `distributing = 0`), todos verificados en [`finance/fondos-myinvestor/`](../../fondos-myinvestor/README.md).
  2. **`0 %` ETFs**, **`0 %` acciones individuales**, **`0 %` *soft close*** y **`0 / 7` comisiones de éxito**.
  3. **Tamaño mínimo efectivo por línea:** ningún fondo pesa menos del **`10,00 %` (`10.000 €`)**, eliminando posiciones pequeñas y simplificando aportaciones mensuales y rebalanceos.
- **Aviso:** Este documento es un análisis técnico de construcción de carteras sobre fichas del repositorio, **no asesoramiento financiero**. La decisión y la ejecución son del titular.

---

## 1. Arquitectura y evolución tras auditoría crítica

Esta propuesta evita los dos extremos ineficientes:
1. **Un indexado 100 % ponderado por capitalización** (`MSCI World` puro) concentra el `72,0 %` en EE. UU. y el `26,6 %` en sus 10 mayores valores tecnológicos.
2. **Una cartera de 12–14 fondos con 40–60 % de gestión activa de RV o comisiones de plataforma (como Rock al `0,41 %`)** encarece la factura fija o complica el mantenimiento sin aportar diversificación real.

La arquitectura final adopta **65 % indexado regional + 20 % activa en dos motores complementarios (SMID cuantitativo + *deep value* europeo) + 15 % escudo flotante único**:
- **Núcleo indexado regional (`65 %`, TER `0,109 %`):** `35 %` `iShares Developed World S` + `10 %` `Fidelity MSCI Europe` + `10 %` `Fidelity MSCI Emerging Markets` + `10 %` `Fidelity MSCI Japan Hedged`.
- **Bloque activo complementario (`20 %`, `0 %` éxito):**
  - `10 %` `GS Global Small CORE` (`LU1599216113`): *small/mid cap* global cuantitativo *blend* (`62,6 %` EE. UU., cartera muy pulverizada, `alpha` positivo 1/3/5A).
  - `10 %` `Ardtur European Focus A EUR` (`IE000267N380`): *deep value* europeo concentrado en energía, consumo defensivo y química/salud (`0 %` tecnología, `0 %` bancos, correlación `17,8` con el índice, beta `0,19`, `28 %` en bonos y caja, 5 ★ Morningstar).
- **Escudo único líquido (`15 %`):** `DWS Floating Rate Notes LC` (`LU0034353002`, TER `0,25 %`, SRRI 1, volatilidad `0,23 %`, `2022 −0,90 %`). Sumado al `2,8 %` de bonos/caja internos de `Ardtur`, deja el tramo defensivo real en `18,1 %` dentro de los `100k` (y `25.000 €` líquidos totales al sumar los `10.000 €` de `Groupama` aparte). *Variante opcional a decisión del titular:* si se desea asumir algo más de riesgo y retorno esperado en el escudo defensivo (apoyándose en `Groupama` como única liquidez plana), `DWS FRN` puede sustituirse 1 a 1 por [`Cobas Renta FI`](../../fondos-myinvestor/mixtos/ES0119207001.md) (`ES0119207001`, 5 ★, TER `0,31 %` con depósito `0,029 %` incluido, `0 %` éxito, `14,5 %` RV *deep value*, `2022 +3,89 %`), lo que eleva la RV real de la cartera al `84,06 %`, la volatilidad del escudo al `2,83 %` y el coste total en `+9 €/año` (`0,371 %` TER).

---

## 2. Composición de la cartera (7 fondos · `0,362 %` TER · `0 / 7` éxito)

| # | Bloque | Fondo (ficha verificada) | ISIN | € | % s/ 100k | TER | €/año | RV int. | 2022 | 3A an. | 5A an. | YTD 2026 | Finect |
| --: | --- | --- | --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --- |
| 1 | **Indexado RV** | [iShares Developed World Index (IE) S Acc EUR](../../fondos-myinvestor/rv-global/IE000ZYRH0Q7.md) | `IE000ZYRH0Q7` | 35.000 € | 35,0 % | **0,06 %** | 21,00 € | 100,0 % | *−12,85 %¹* | *+17,44 %¹* | *+10,02 %¹* | +14,33 % | [Finect](https://www.finect.com/fondos-inversion/IE000ZYRH0Q7-Ishares_dev_wld_idx_ie_s_acc_eur) |
| 2 | **Indexado RV** | [Fidelity MSCI Europe Index Fund EUR P Acc](../../fondos-myinvestor/rv-europa/IE00BYX5MD61.md) | `IE00BYX5MD61` | 10.000 € | 10,0 % | 0,10 % | 10,00 € | 99,3 % | −9,29 % | +16,68 % | +9,52 % | +14,90 % | [Finect](https://www.finect.com/fondos-inversion/IE00BYX5MD61-Fidelity_msci_europe_indx_eur_p_acc) |
| 3 | **Indexado RV** | [Fidelity MSCI Emerging Markets Index Fund P-ACC-EUR](../../fondos-myinvestor/rv-emergentes/IE00BYX5M476.md) | `IE00BYX5M476` | 10.000 € | 10,0 % | 0,20 % | 20,00 € | 99,03 % | −15,25 % | +16,95 % | +6,12 % | +14,95 % | [Finect](https://www.finect.com/fondos-inversion/IE00BYX5M476-Fidelity_msci_emerg_mkts_indx_eur_p_acc) |
| 4 | **Indexado RV** | [Fidelity MSCI Japan Index Fund P-ACC-EUR (hedged)](../../fondos-myinvestor/rv-japon/IE00BYX5NH74.md) | `IE00BYX5NH74` | 10.000 € | 10,0 % | 0,20 %² | 20,00 € | ~100,0 % | −6,37 % | +20,14 % | +16,30 % | +13,89 % | [Finect](https://www.finect.com/fondos-inversion/IE00BYX5NH74-Fidelity_msci_japan_index_eur_p_acc_h) |
| — | *Subtotal 1* | *Pieza indexada regional (4 fondos)* | — | *65.000 €* | *65,0 %* | *0,109 %* | *71,00 €* | *64,83 %* | *−11,67 %* | *+17,66 %* | *+10,31 %* | *+14,45 %* | — |
| 5 | **Activa RV** | [Goldman Sachs Global Small CORE Equity Acc EUR](../../fondos-myinvestor/rv-global/LU1599216113.md) | `LU1599216113` | 10.000 € | 10,0 % | 1,39 % | 139,00 € | 98,01 % | −10,26 % | +18,30 % | +9,11 % | +16,71 % | [Finect](https://www.finect.com/fondos-inversion/LU1599216113-Gs_glb_sm_cp_core_eq_othccy_acc_eursnap) |
| 6 | **Activa RV** | [Ardtur European Focus Fund - EUR A ACC](../../fondos-myinvestor/rv-europa/IE000267N380.md) | `IE000267N380` | 10.000 € | 10,0 % | 1,14 % | 114,00 € | 72,52 % | *n/d³* | **+23,20 %** | **+17,14 %** | **+23,92 %** | [Finect](https://www.finect.com/fondos-inversion/IE000267N380) |
| — | *Subtotal 2* | *Motores activos complementarios (2 fondos, 0 % éxito)* | — | *20.000 €* | *20,0 %* | *1,265 %* | *253,00 €* | *17,05 %* | *—* | *+20,75 %* | *+13,12 %* | *+20,32 %* | — |
| 7 | **Escudo** | [DWS Floating Rate Notes LC](../../fondos-myinvestor/renta-fija/LU0034353002.md) | `LU0034353002` | 15.000 € | 15,0 % | 0,25 % | 37,50 € | 0,0 % | −0,90 % | +3,32 % | +2,54 % | +2,14 % | [Finect](https://www.finect.com/fondos-inversion/LU0034353002-Dws_floating_rate_notes_lc) |
| **TOT.** | **Invertible** | **7 fondos · 5 gestoras · 0 % éxito** | — | **100.000 €** | **100,0 %** | **0,362 %** | **361,50 €** | **81,89 %** | **—** | **+16,13 %** | **+9,71 %** | **+13,77 %** | — |
| *Fuera* | *Colchón* | *Groupama Trésorerie IC (colchón de emergencia)* | `FR0000989626` | *10.000 €* | — | *0,07 %* | *7,00 €* | *0,0 %* | *~0,00 %* | *+2,98 %* | *—* | *—* | [Finect](https://www.finect.com/fondos-inversion/FR0000989626) |
| **CONS.** | **Total** | **100.000 € libres + 10.000 € colchón aparte** | — | **110.000 €** | — | **0,335 %** | **368,50 €** | **74,44 %** | **—** | **+14,93 %** | — | — | — |

*¹ La clase S de `iShares Developed World` nació el 21/08/2025 y no publica 2022, 3A ni 5A propios; las cifras en cursiva usan como proxy del mismo índice MSCI World EUR el historial de `Vanguard Global Stock EUR Acc` (`IE00B03HD191`). ² `Fidelity MSCI Japan Hedged` publica `0,20 %` de TER en MyInvestor/Finect y `0,15 %` de ongoing charges en su factsheet oficial (con `0,15 %`, el TER total de la cartera baja a **`0,357 %` = `356,50 €/año`**). ³ `Ardtur European Focus A EUR` no publica año natural 2022 en Finect ni tiene cobertura en quefondos.*

---

## 3. Radiografía *look-through* (clases de activo y sesgos declarados)

### 3.1. Clases de activo reales

| Clase de activo subyacente | Importe (€) | % s/ 100k | % s/ 110k (c/ Groupama) |
| --- | --: | --: | --: |
| **Renta variable efectiva (*look-through*)** | **81.886 €** | **81,89 %** | **74,44 %** |
| **Renta fija flotante (`DWS FRN`) + bonos/caja internos (`Ardtur` y resto)** | **18.114 €** | **18,11 %** | **16,47 %** |
| **Colchón monetario intocable (`Groupama`)** | *10.000 €* | — | **9,09 %** |
| **Total bajo riesgo + liquidez (con Groupama)** | *28.114 €* | *18,11 %* | **25,56 %** |

### 3.2. Sesgos conscientes declarados
- **Desconcentración de EE. UU. y megacaps:** `iShares Developed World` queda acotado al `35 %` (`~25,2 %` del total en *large cap* EE. UU.), complementado con `10 %` en `GS Global Small CORE` (`62,6 %` en *small/mid* EE. UU., cero solape con las 7 Magníficas).
- **Dos motores activos opuestos:** `GS Global Small CORE` aporta gestión cuantitativa *blend* de pequeñas compañías globales, mientras `Ardtur European Focus` aporta *deep value* europeo concentrado en energía (`23,7 %`), consumo defensivo (`22,8 %`) y materiales/salud, sin bancos ni tecnología y con un `28 %` de bonos/caja.
- **Japón cubierto a EUR (`10 %`):** `Fidelity MSCI Japan Hedged` elimina la erosión por debilidad del yen, renunciando a ganancias cambiarias si el yen se aprecia con fuerza.
- **Escudo sin duración larga:** al consolidar el escudo en `DWS Floating Rate Notes` (`15 %`), se elimina el riesgo de caídas por subidas de tipos (como el `−17,94 %` de la soberana euro larga en 2022), asumiendo a cambio que el escudo no sube por precio si el BCE recorta tipos en una recesión deflacionaria.

---

## 4. Estrés, costes y proyecciones a 15 años (2026 → 2041)

### 4.1. Pruebas de caída (ilustrativas)

- **Escenario recesión severa tipo 2008** *(hipótesis: RV `−40 %`, `DWS FRN` `−2 %`, bonos/caja internos de `Ardtur` `0 %`)*: **`−33.054 €` (`−33,05 %` s/ 100k · `−30,05 %` s/ 110k)**.
- **Escenario estanflación / subida de tipos (estilo 2022):** el escudo en `DWS FRN` (`−0,90 %` en 2022) y el sesgo *value* sin tecnología de `Ardtur` amortiguan el impacto frente a carteras con deuda soberana larga (Cartera Rock cayó `−15,5 %` en 2022 por sus bonos a 20+ años).

### 4.2. Proyecciones a 15 años y comparativa con Cartera Rock y el repositorio

| Escenario (horizonte 15 años, 100.000 € base) | Retorno neto anual | Capital sin aportaciones | Capital con `1.000 €/mes` *(280k aport.)* |
| --- | --: | --: | --: |
| **Test neutro `ranking-deepseek`** *(6,0 % RV / 3,0 % escudo, `0 %` alfa)* | **5,10 %** | **210.735 €** | **477.574 €** |
| **Escenario central** *(7,2 % RV global-SMID / 3,2 % escudo)* | **6,11 %** | **243.549 €** | **533.108 €** |

Comparación directa bajo la **misma hipótesis neutra (`6 %` RV / `3 %` resto, `0 %` alfa)**:

| Cartera | Fondos | % Indexado | RV real | Coste total | 100k → 15 años |
| --- | :-: | --: | --: | --: | --: |
| [`cartera-definitiva-40`](../../laboratorio-carteras/cartera-definitiva-40/100k.md) | 6 | 100,0 % | 83,39 % | 0,092 % | ~221.800 € |
| **`cartera-ai-82-18-7-fondos` (esta propuesta)** | **7** | **65,0 %** | **81,89 %** | **0,362 %** | **210.735 €** |
| **Cartera Rock (MyInvestor)** *(0,11 % TER + 0,30 % plataforma)* | 9 | ~86,0 % | 78,00 % | 0,410 % | 205.824 € |
| [`cartera-ai-definitiva-final` (`option-0.md`)](../../laboratorio-carteras/cartera-ai-definitiva-final/option-0.md) | 13 | 43,0 % | 84,24 % | 0,784 % | 200.393 € |

- **Sobrecoste frente a una cartera 100 % indexada al `0,10 %`:** `261,50 €/año`, lo que fija un ***break-even alpha* de `+0,75 pp/año`** sobre los `35.000 €` de gestión activa (`GS Global Small CORE` + `Ardtur` + `DWS FRN`). Frente a **Cartera Rock (`0,410 %`)**, esta propuesta ahorra **`48,50 €/año`** desde el primer día.

---

## 5. Plan de ejecución desde `cartera-actual.md`

**Ruta de Rock.** La app muestra como cursado el traspaso de Rock al **BlackRock ICS Euro
Ultra Short Bond Fund Core Acc EUR** (`IE00B1B82251`). Cuando aparezcan las participaciones
disponibles, traspasar directamente a **iShares Developed World S** (`IE000ZYRH0Q7`). Los
`10.000 €` del colchón en **Groupama Trésorerie IC** (`FR0000989626`) quedan reservados para
emergencias. [Ficha oficial de BlackRock](https://www.blackrock.com/cash/en-gb/products/229233/blackrock-ics-euro-ultra-short-bond-core-acc-fund)

### Órdenes que se pueden adelantar

- **Empezar por Carmignac → Emergentes (`10.000 €` parcial)** y **Gamma → Japón cubierto
  (posición total, unos `8.000 €`)**. Los orígenes están en la cartera manual y son distintos.
  Completar Japón con el total de **MyInvestor Value C** (unos `2.000 €`) cuando la app admita
  la siguiente entrada al mismo destino. Comprobar saldos disponibles y órdenes pendientes en
  la cuenta manual antes de firmar.
- **Mover Neuberger Short Duration → DWS** por traspaso total (unos `22.000 €`). Los totales de
  **Cobas International, NB Next Gen Space Economy y UBS China** también pueden pasar a DWS a
  medida que la app admita cada entrada. La suscripción de efectivo a DWS es independiente
  de Rock si hay saldo libre. De los `10.000 €` de efectivo previsto, reservar primero lo
  necesario para completar World. Si el abono real de Rock aún es incierto, se puede aplazar
  la suscripción a DWS y empezar con los traspasos de fondos.
- **Europa requiere comprobar la cuenta y el ISIN.** El traspaso parcial **DNCA → Fidelity
  Europe (`10.000 €`)** sale de la cartera manual, pero el fondo de destino (`IE00BYX5MD61`)
  también tiene un traspaso saliente desde Rock. Cursarlo si la app permite firmar en la cuenta
  manual. Si aparece un bloqueo por la orden pendiente, esperar a que se resuelva esa orden.
- **Los dos activos pueden empezar antes de que termine Rock** si los traspasos de entrada
  ya han dejado saldo suficiente disponible en DWS para cada parcial de `10.000 €`. Usar
  primero una orden desde DWS y comprobar su liquidación y el saldo restante antes de cursar
  la segunda. El resto de DNCA y Carmignac se mueve a DWS tras liquidarse el parcial de cada origen.

### Órdenes que dependen de Rock

- **BlackRock → World.** Confirmar en la app que la posición está disponible y que la clase S
  se puede contratar desde la cuenta de valores donde se abone Rock. Si la app no permite usar
  esa cuenta o se quiere consolidar World con la cuenta manual, MyInvestor indica que se puede
  consultar un cambio de referencia en el **910 005 961**.
  [Operativa de carteras automatizadas de MyInvestor](https://myinvestor.es/ayuda/preguntas-frecuentes/inversion/)
- **Suscripción de ajuste a World.** Descontar de `35.000 €` el importe realmente abonado en
  World. Si el resultado queda por encima de la liquidez libre, o si el importe abonado ya
  supera el objetivo, recalcular con los saldos reales antes de cursar el ajuste. Los importes
  de los traspasos totales en la tabla son estimaciones, según el valor liquidativo de ejecución.
  [Preguntas frecuentes sobre fondos de MyInvestor](https://myinvestor.es/inversion/fondos-inversion/buscador/)

| Fase | Origen | ISIN origen | Destino | ISIN destino | Importe | Tipo |
| :-: | --- | --- | --- | --- | --: | --- |
| **Cursada** | Cartera Rock (entera) | *9 fondos Rock* | `BlackRock ICS Euro Ultra Short Bond Core Acc EUR` | `IE00B1B82251` | ~30.000 € | Traspaso total, abono por comprobar |
| **Mientras Rock se liquida** | `Carmignac Portfolio Credit A` | `LU1623762843` | `Fidelity MSCI EM P` | `IE00BYX5M476` | 10.000 € | Traspaso parcial |
| **Mientras Rock se liquida** | `Gamma Global A` | `ES0140794001` | `Fidelity MSCI Japan Hedged P` | `IE00BYX5NH74` | 8.000 € | Traspaso total |
| **Mientras Rock se liquida** | `MyInvestor Value C` | `ES0165243025` | `Fidelity MSCI Japan Hedged P` | `IE00BYX5NH74` | 2.000 € | Traspaso total |
| **Mientras Rock se liquida** | `Neuberger Short Duration U` | `IE00BL1GVT98` | `DWS Floating Rate Notes LC` | `LU0034353002` | 22.000 € | Traspaso total |
| **Mientras Rock se liquida** | `Cobas International P` | `LU1598719752` | `DWS Floating Rate Notes LC` | `LU0034353002` | 1.000 € | Traspaso total |
| **Mientras Rock se liquida** | `NB Next Gen Space Economy` | `IE00018YKVN0` | `DWS Floating Rate Notes LC` | `LU0034353002` | 1.000 € | Traspaso total |
| **Mientras Rock se liquida** | `UBS MSCI China All Shares` | `LU1815002040` | `DWS Floating Rate Notes LC` | `LU0034353002` | 1.000 € | Traspaso total |
| **Mientras Rock se liquida, si hay efectivo libre** | Liquidez nueva | *Cuenta* | `DWS Floating Rate Notes LC` | `LU0034353002` | Hasta 5.000 € previstos, tras reservar el ajuste de World | Suscripción |
| **En cuanto la app admita el destino en la cuenta manual** | `DNCA Invest Alpha Bonds A` | `LU1694789451` | `Fidelity MSCI Europe P` | `IE00BYX5MD61` | 10.000 € | Traspaso parcial |
| **Tras liquidar Rock** | `BlackRock ICS Euro Ultra Short Bond Core Acc EUR` | `IE00B1B82251` | `iShares Developed World S` | `IE000ZYRH0Q7` | Saldo liquidado de Rock | Traspaso total previsto |
| **Tras conocer el abono en World** | Liquidez nueva | *Cuenta* | `iShares Developed World S` | `IE000ZYRH0Q7` | Diferencia hasta 35.000 €, estimada en 5.000 € | Suscripción |
| **Con saldo disponible en DWS** | `DWS Floating Rate Notes LC` | `LU0034353002` | `GS Global Small CORE Acc` | `LU1599216113` | 10.000 € | Traspaso parcial |
| **Con saldo disponible en DWS** | `DWS Floating Rate Notes LC` | `LU0034353002` | `Ardtur European Focus A` | `IE000267N380` | 10.000 € | Traspaso parcial |
| **Tras liquidar el parcial del mismo origen** | `DNCA Invest Alpha Bonds A` *(resto)* | `LU1694789451` | `DWS Floating Rate Notes LC` | `LU0034353002` | ~3.000 € | Traspaso total |
| **Tras liquidar el parcial del mismo origen** | `Carmignac Portfolio Credit A` *(resto)* | `LU1623762843` | `DWS Floating Rate Notes LC` | `LU0034353002` | ~2.000 € | Traspaso total |

**Verificación de cierre:**
- `iShares Developed World S`: `35.000 €` objetivo, con el saldo real de Rock más el ajuste de efectivo
- `Fidelity MSCI Europe P`: `10.000 €`
- `Fidelity MSCI EM P`: `10.000 €`
- `Fidelity MSCI Japan Hedged P`: `8.000 + 2.000 = 10.000 €`
- `GS Global Small CORE Acc`: `10.000 €`
- `Ardtur European Focus A`: `10.000 €`
- `DWS Floating Rate Notes LC`: `5.000 + 22.000 + 1.000 + 1.000 + 1.000 − 10.000 − 10.000 + 3.000 + 2.000 = 15.000 €` con los importes de referencia. Ajustar la suscripción a DWS al saldo y al efectivo reales.
- `Groupama Trésorerie IC`: `10.000 €` reservados para el colchón.


### Seguimiento de la migración

Registro del 08/12/2026, a partir de lo comunicado por el titular. El estado y el importe
de cada orden se actualizarán con el justificante o la posición liquidada de MyInvestor.

| Paso | Decisión o estado | Confirmación pendiente |
| --- | --- | --- |
| 1. Salida de Rock | Se eligió «Traspasar a un fondo» al cancelar Rock. La app ofreció BlackRock ICS Euro Ultra Short Bond Core Acc EUR (`IE00B1B82251`) como destino y mostró «la orden se ha realizado». | Fecha de liquidación, importe y participaciones disponibles en la cuenta de valores. |
| 2. Elección del destino siguiente | Se valoró usar Groupama Trésorerie IC como puente. Una vez identificado BlackRock como primer destino, el titular decidió continuar por traspaso directo a iShares Developed World S (`IE000ZYRH0Q7`). Los `10.000 €` de Groupama son el colchón de emergencia. | Confirmar en la app que World admite el traspaso desde la cuenta de BlackRock. |
| 3. Migración de la cartera manual | El titular quiere avanzar durante la espera. Los primeros traspasos previstos son Carmignac → Emergentes, Gamma → Japón cubierto y Neuberger → DWS. La tabla de órdenes recoge los parciales, los totales y sus dependencias. | Verificar saldos, cursar las órdenes que admita la app y registrar su ejecución. |
| 4. Abono y ajuste de World | El traspaso BlackRock → World se cursará cuando las participaciones de BlackRock estén disponibles. La suscripción de ajuste se calcula con el abono real y el objetivo de `35.000 €`. | Registrar ambos importes y su cuenta de valores. |
| 5. Cierre | Completar los traspasos pendientes de la cartera manual y contrastar las siete posiciones con sus objetivos. | Registrar saldos finales, diferencias frente al objetivo y fecha de cierre. |

Para cada orden que se confirme, anotar **fecha, origen y destino con ISIN, tipo de orden,
importe solicitado, importe liquidado y estado**. El justificante distingue la fecha de
solicitud de la de liquidación. La única solicitud comunicada hasta este registro es la de Rock.

---

## 6. Operativa, descartes y gobierno a 15 años

### 6.1. Comprobaciones previas obligatorias en MyInvestor
1. **Suscripción bonificada al `0 %` en pantalla:** los folletos de `DWS Floating Rate Notes LC` (hasta `1 %`) y `GS Global Small CORE` (hasta `5,50 %`) declaran comisión máxima de entrada; confirmar `0,00 %` en la boleta previa antes de firmar.
2. **Acceso y custodia en clase S:** `iShares Developed World S` (`IE000ZYRH0Q7`) declara mínimo institucional de `200 M€` en folleto (comercializado en MyInvestor con mínimo `0 €`); confirmar en pantalla que sigue abierto sin comisión de custodia.
3. **Liquidez y acceso a `Ardtur European Focus A EUR` (`IE000267N380`):** la clase A EUR es pequeña (`2,7 M€` sobre un fondo de `1.423 M€`); confirmar contratación disponible en MyInvestor sin comisión de entrada ni mínimo restrictivo.
4. **Aportación mensual (ejemplo `1.000 €/mes`):** repartir proporcionalmente (`350 / 100 / 100 / 100 / 100 / 100 / 150 €`) o dirigir la aportación entera al bloque más alejado de su peso objetivo para rebalancear sin traspasos.

### 6.2. Descartes documentados de esta arquitectura

| Fondo descartado | ISIN | Motivo numérico del descarte |
| --- | --- | --- |
| `DWS USD Floating Rate Notes LD` | `LU0041580167` | Clase de **distribución** (reparte cupón anual, peaje fiscal IRPF), divisa USD sin cubrir (volatilidad EUR `5,18 %` vs `0,23 %`) y TER `0,35 %` vs `0,25 %` del `DWS FRN EUR`. |
| `MyInvestor Value C` | `ES0165243025` | TER `1,45 %` + **comisión de éxito del `9 %`**, alta concentración cíclica (`68 %`) y volatilidad 1A `17,92 %`; rompe la regla de `0 %` éxito. |
| `Neuberger Short Duration U` | `IE00BL1GVT98` | `13 %` *high yield* + `18 %` titulizaciones, `2022 −5,68 %` y `2026 YTD +0,01 %`: demasiado riesgo de crédito para ser el único escudo. |
| `DNCA Invest Alpha Bonds A / B` | `LU1694789451` / `LU1694789535` | TER `1,31 %` (A) / `1,51 %` (B) + **comisión de éxito del `20 %`**: encarece demasiado el tramo defensivo frente a `DWS FRN` (`0,25 %`). |
| `iShares Euro Government Bond D` | `IE00BD0NC037` | Retirado el 08/12/2026 al simplificar el escudo a un único fondo líquido sin riesgo de duración (`2022 −17,94 %`). |
| `Cobas Renta FI` | `ES0119207001` | No entra por defecto al priorizar un escudo SRRI 1 puro (`DWS FRN`, vol `0,23 %`), pero queda como **sustituto opcional 1 a 1 a decisión del titular** si busca algo más de riesgo/retorno en el escudo defensivo (5 ★, TER `0,31 %`, `0 %` éxito, `14,5 %` RV interna → RV total `84,06 %`, vol `2,83 %`, `+9 €/año`). |
| `GSQuartix Bloomberg Commodity A` | `LU0397155978` | Volatilidad 3A `12,00 %` (`2023 −10,96 %`) y TER `1,15 %`: cobertura táctica de inflación, no escudo defensivo fiable. |
| `Palm Harbour Global Value F` | `LU1935059029` | Patrimonio pequeño (`59,3 M€`), YTD `2026 +6,93 %`; descartado frente a `GS Small CORE` y `Ardtur`. |

### 6.3. Reglas de rebalanceo y revisión
- **Bandas de rebalanceo:** ±5 pp en cualquier línea (o ±5 pp en el bloque RV/Escudo `82/18`), preferiblemente con nuevas aportaciones o mediante traspaso entre fondos (`0 €` IRPF).
- **Gatillo anticrisis (uso de `DWS Floating Rate Notes`):** si el MSCI World cae `≥ −20 %` desde máximos, traspasar `5.000 €` de `DWS FRN` a `iShares Developed World S` y `GS Small CORE`; si alcanza `−35 %`, otros `5.000 €`. **Los `10.000 €` del colchón de emergencia quedan fuera de los rebalanceos.**
- **Prueba de alfa de los dos fondos activos de RV (revisión 2031):** evaluar a 5 años `GS Global Small CORE` (`LU1599216113`) contra `Vanguard Global Small-Cap Index` (`IE00B42W4L06`, TER `0,30 %`) y `Ardtur European Focus` (`IE000267N380`) contra `Fidelity MSCI Europe` (`IE00BYX5MD61`, TER `0,10 %`). Si alguno no supera a su referencia neto de comisiones tras un ciclo completo, traspasarlo al indexado (`0 €` IRPF); traspasar ambos rebajaría el TER total al **`0,149 %` (`148,50 €/año`)**.
