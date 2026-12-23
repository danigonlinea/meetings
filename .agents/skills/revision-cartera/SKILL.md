---
name: revision-cartera
description: Usar cuando toque la revisión trimestral de una cartera o cuando el usuario pregunte "¿toca cambiar el % de RV?". Revisa cada cartera contra sus propios criterios y escribe la revisión; no puntúa señales y no decide.
---

# Revisión de la cartera

## Metadatos

- Carpeta: `investment/portfolio/`. Las dos cuentas tienen su foto en
  `cartera-myinvestor/cartera-actual.md` y `cartera-renta4/cartera-actual.md`.
  Usa las propuestas del Paso 1 como criterio de revisión local.
- Salida: `investment/portfolio/revision-YYYY-QN.md` con `type: portfolio-review`.
- Esta skill **no decide** el % de RV ni ejecuta órdenes. Ordena los hechos y escribe la revisión.

## Regla de oro

**Las carteras son independientes y lo único que las distingue es el criterio que siguen.** No hay medidor
común, ni índice de temperatura, ni puntuación de señales que mueva el % de renta variable. El % es una
decisión del dueño y se cambia con un argumento escrito y fechado.

No inventes un instrumento para justificar un cambio. Si el dueño quiere cambiar el %, escribe el argumento
(horizonte, liquidez, tolerancia, coste, estilo) y la fecha; el número es suyo.

## Paso 1: Fija el criterio de cada cartera

Antes de mirar ningún dato, escribe en la revisión **qué criterio sigue cada cartera**, sacado de su propio
documento y no de una plantilla:

| Cuenta | Criterio de revisión |
| --- | --- |
| MyInvestor | `cartera-myinvestor-propuesta/propuesta-actual.md`, §6.3 «Reglas de rebalanceo y revisión» |
| Renta 4 | `cartera-renta4-propuesta-deepseek/propuesta-actual.md`, §8 «Reglas de gobierno» |

Indica si la propuesta sigue pendiente de ejecución cuando compares sus criterios con la foto.

Si una cartera no tiene criterio escrito, eso es el hallazgo de la revisión: se escribe antes de proponer
nada.

## Paso 2: Comprueba los hechos de cada cartera

Solo datos con fuente y fecha; sin dato, `no verificado`:

- **Posiciones y pesos** de su fichero, contra las fichas de la plataforma (MyInvestor MCP o Renta 4).
- **Coste real** (TER + comisiones de la plataforma) y si alguna clase ha cambiado de precio.
- **Deriva de pesos**: qué bloque se ha separado más de 5 pp de lo escrito.
- **Caída asumida** con las dos fórmulas de la cartera: −(40 % × RV + 3 % × RF) y el caso estresado.
- **Vehículos**: *soft close*, cambio de gestor, cambio de política, historial que ya se puede juzgar.

- **Divisa y clases de destino.** Si hay exposición material o un cambio pendiente,
  aplica [cobertura-divisa](../cobertura-divisa/SKILL.md). Compara la foto con el destino
  y comprueba si alguna lección desde la propuesta anterior afecta a una orden aún abierta.
  Registra la alternativa, el criterio aplicado y la decisión o el dato pendiente.

## Paso 3: Escribe la revisión

`investment/portfolio/revision-YYYY-QN.md`, con estas secciones:

1. **Criterio de cada cartera** (tabla del Paso 1, actualizada).
2. **Hechos que han cambiado** desde la revisión anterior, con fuente y fecha.
3. **Qué se separa de su criterio**, cartera por cartera. Si nada, se dice.
4. **Qué se propone** y qué costaría en caída y en retorno.
5. **Lo que no se puede saber** con los datos de hoy.
6. **Decisión del dueño**: el % de RV y si se ejecuta. Nunca lo rellenes tú.

## Paso 4: Cierra

```bash
python3 tools/build_index.py && python3 tools/verify.py
```

Actualiza el estado en `investment/portfolio/README.md` solo si el dueño aprueba el cambio. Si no hay decisión,
el estado sigue siendo el vigente.
