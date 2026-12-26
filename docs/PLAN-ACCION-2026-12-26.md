---
title: "Plan de acción — 26 de diciembre de 2026"
date: 2026-12-26
type: revision
category: finance
tags: [plan, accion, cobertura, cartera, informe-semanal, ingesta]
status: final
---

# Plan de acción — 26/12/2026

Estado verificado: `main` en `29c1872` igual a `origin/main`; `verify.py` con 0 errores y 2 avisos
(dos resúmenes con transcripción pegada). Repo de datos/docs: commits directos en `main`.

## Hecho en esta sesión

1. **Ingesta de los dos vídeos pendientes** de La Pizarra de Andrés (18/12 volatilidad y 20/12
   lotería), con `ytpipe --lang es`, resumen completo, fichas, seguimiento de vídeos, páginas de
   conocimiento (`cobertura-divisa.md`, `macro-y-mercados.md`, `fiscalidad-y-jubilacion.md`) y un
   caso nuevo en `casos.md`. Informe semanal del 26/12 actualizado con la nota de cierre.
2. **Corregido el hueco de `tools/nuevos.py`**: el canal ahora lista todo el feed RSS no ingerido
   (antes filtraba por fecha de última ingesta, así que un vídeo saltado desaparecía para
   siempre). MyInvestor mantiene el corte para no arrastrar el backlog de 140 webinars.
   Skill `informe-semanal` actualizada.
3. **Revisión `cobertura-divisa` del ajuste pendiente de World** registrada en
   `propuesta-actual.md` §6.1: EUR/USD 1,0695 (percentil 0,8 del último año), tres clases
   comparadas con datos del MCP, coste de cubrir (+0,08/+0,11 pp de TER más 0,85–1,10 pp de
   carry) frente al efecto divisa (±3.200–3.900 € por ±10 % sobre 35.000 €).

## Pendiente — requiere al titular o la app (local)

- **Suscripción de ajuste en efectivo a World (~5.000 €, semana del 28/12)**: confirmar el abono
  real de `BlackRock → World` y elegir clase (sin cubrir `IE000ZYRH0Q7` o cubierta
  `IE000M0KK797` / `IE00BYX5P602`). No consta ejecutada en el repo; no se marca como hecha.
- **Registrar fechas e importes liquidados reales** de todas las órdenes de migración
  (25/12/2026) y escribir una nueva foto de `cartera-actual.md` (la verificada sigue a 30/10).
- **Gastos mensuales reales** para dimensionar el colchón de `Groupama`.
- **fLAB Core / fLAB Equity (LU1353746792, LU2972959774)**: confirmar disponibilidad, comisión
  efectiva y contratación en pantalla de MyInvestor (pendiente del informe del 26/12).
- **Clase del ejemplo de Andrés del 18/12** (S&P 500 en euros frente al índice en dólares) sin
  ISIN; su vídeo sobre el Euro Hedge queda por ingerir cuando salga.

## Por revisar

- Dos avisos de `verify.py`: resúmenes con transcripción pegada (07/10 y 09/10/2026). No bloquean.
- Backlog de AI Engineer: 176 charlas pendientes en `ai/ai-engineer/catalogo.md` (10 ingeridas el
  26/12: de Yacine Mahdid a George Fraser); fuera de la pasada financiera salvo encargo.
- Candidatos del 26/12 (fLAB Core, fLAB Equity, Nextil) sin incorporar; solo seguimiento.

## Por implementar (mejoras del repo, opcionales)

- Nada urgente. Valorar un aviso en `nuevos.py` cuando el feed RSS del canal tenga más de un
  vídeo pendiente de hace más de una semana (hoy ya se listan todos).
