---
title: "Auditoría de la base de conocimiento del inversor"
date: 2026-12-11
type: revision
category: finance
tags: [auditoría, aprendizaje, reglas, trazabilidad]
status: final
---

# Auditoría de la base de conocimiento del inversor

Revisión de los 11 documentos de `finance/conocimiento/` en la versión `50ad329`.
Contrasté el mapa temático, el registro de vídeos, el verificador y la skill que
aplica la guía. Probé la utilidad de las reglas con ejercicios del repositorio
y cifras fechadas. La revisión mide si se pueden aplicar y mantener las reglas.

## Veredicto

La carpeta está bien organizada como guía de aprendizaje. Define dónde viven las
reglas generales, las específicas y los ejercicios. Para usarla como herramienta de
análisis recurrente hace falta una unidad de trabajo más precisa. Cada regla debería
identificar un dato que se pueda obtener, una comprobación que otro lector pueda
repetir y la consecuencia que tiene el resultado sobre la hipótesis o la decisión.
Se puede incorporar ese formato dentro de las páginas actuales.

## Hallazgos

| Prioridad | Hallazgo y efecto |
| --- | --- |
| Alta | **Algunas preguntas dejan decisiones importantes al lector.** «¿Qué sostiene la liquidez del ETF?» indica qué mirar en general, pero no especifica qué datos de una orden concreta guardar ni cuándo repetir la comprobación. En renta fija, «revisa el riesgo de impago y la sensibilidad» agrupa dos preguntas que requieren datos distintos. Dos lectores podrían aplicarlas de forma diferente y llegar a conclusiones que luego no puedan comparar. [ETF](../../finance/conocimiento/etf.md#fondos-cotizados-etf) · [Renta fija](../../finance/conocimiento/renta-fija.md#renta-fija-y-crédito) |
| Alta | **La cobertura de vídeos es mayor que la trazabilidad de las reglas.** Hay 101 filas y 101 resúmenes financieros. Solo 5 filas incluyen un enlace a una página de la guía y ninguna apunta a una regla individual. Las otras 96 incluyen tanto aportes reutilizables como contexto. Por ejemplo, Ackman figura como fuente de contabilidad y precio, pero desde su fila no se llega a las comprobaciones correspondientes. El verificador controla presencia y unicidad de resúmenes. [Seguimiento](../../finance/conocimiento/seguimiento-videos.md#seguimiento-de-vídeos-de-la-base-de-conocimiento-del-inversor) · [Verificador](../../tools/verify.py) |
| Media | **La rutina mensual vuelve a explicar análisis de negocio y valoración.** En acciones, las mismas comprobaciones aparecen en el análisis previo a la compra y en la búsqueda mensual. La sección mensual sí aporta un paso propio, que es registrar la previsión antes de ver los resultados y compararla después. Conviene conservar ese paso y referenciar las comprobaciones de valoración para que se mantengan en un solo sitio. [Acciones](../../finance/conocimiento/acciones.md#cómo-buscar-empresas-cada-mes) |
| Media | **Los ejercicios sirven para enseñar y aún faltan para probar si una regla se puede repetir.** Hay cuatro ejercicios con respuesta en Casos. El de exposiciones permite repetir el cálculo. El de cambio de tesis enseña a formular la pregunta adecuada, y Brookfield muestra un análisis completo. Un resultado esperado, incluido cuándo la evidencia es insuficiente, facilitaría practicar con otros casos y detectar errores al aplicar la regla. [Ejercicios](../../finance/conocimiento/casos.md) · [Caso de Brookfield](analisis-empresa-brookfield-bn-2026-12-09.md#cuánto-pagaría-según-los-supuestos) |

Si «analista técnico» se refiere a analizar gráficos, tendencias y volumen,
el alcance actual se centra en el análisis fundamental, los fondos, las carteras y
la ejecución de órdenes. [Negociación en bolsa](../../finance/conocimiento/negociacion-en-bolsa.md)
enseña a leer precios y tamaños disponibles para ejecutar una orden. El estudio
de señales sobre series de precios sería un ámbito propio, con pruebas distintas.

## Pruebas que sí se pueden repetir

- **Cartera.** Recalculé el ejemplo del solapamiento. Con mitad de la cartera en
  un índice con 70 % de exposición a EE. UU. y mitad en otro con 100 %, la
  exposición total es 85 %. Son 15 puntos porcentuales adicionales frente al
  primer índice por sí solo. Los pesos del ejercicio tienen su fuente y su cálculo.
  [Ejercicio de solapamiento](../../finance/conocimiento/casos.md#dos-fondos-distintos-pueden-aumentar-la-misma-exposición)
- **Empresa.** Recalculé los tres valores del primer método del caso de Brookfield
  (25,20, 41,65 y 57,00 USD) y el valor de 42,83 USD de la segunda comprobación.
  Coinciden con el informe. Los supuestos quedan visibles y se puede seguir cómo
  influyen en el resultado al precio de aquella fecha.
  [Valoración fechada](analisis-empresa-brookfield-bn-2026-12-09.md#cuánto-pagaría-según-los-supuestos)
- **Mantenimiento.** El verificador confirmó 103 resúmenes en el repositorio y
  una fila por cada uno de los 101 financieros. Los dos avisos corresponden a
  transcripciones pegadas. El mapa ya define qué reglas son comunes a fondos y ETF
  y qué comprobaciones solo se aplican al vehículo concreto.
  [Mapa temático](../../finance/conocimiento/README.md)

## Formato propuesto

**Regla de ejemplo — mide cuánto aumenta una exposición al incorporar un fondo.**

| Campo | Qué escribe el analista |
| --- | --- |
| Cuándo aplica | Al añadir un fondo a una cartera o cambiar sus pesos cuando una concentración pueda alterar la decisión. |
| Datos | Peso de cada fondo en la cartera antes y después. Peso del país, sector o empresa dentro de cada fondo, con fecha de la ficha. |
| Comprobación | Multiplica el peso de cada fondo por su exposición a ese riesgo y suma los resultados. Anota el peso total antes y después y la diferencia en puntos porcentuales. |
| Consecuencia | Compara el resultado con el límite que el análisis haya fijado. Si lo supera, revisa el tamaño o el fondo elegido. Si faltan posiciones relevantes, declara la exposición como incompleta y señala qué ficha falta. |
| Respaldo | [Criterio de construcción](../../finance/conocimiento/carteras.md#construcción) · [Ejemplo del 70 % al 85 %](../../finance/conocimiento/casos.md#dos-fondos-distintos-pueden-aumentar-la-misma-exposición) · [Vídeo, 1:09:03](https://www.youtube.com/watch?v=Xjzly1_L2uI&t=4143s) |

El límite de concentración pertenece al análisis que aplica la regla. El titular
o el mandato determinan qué concentración es aceptable. El dato objetivo es el
peso resultante con las entradas indicadas.

## Orden de mejora

1. Aplicar primero el formato a reglas de uso frecuente, como caja sostenible,
   grado de concentración, comparabilidad de resultados y liquidez de una orden.
   Dar a cada regla un encabezado enlazable en su página.
2. Desde cada regla, enlazar el pasaje y distinguir el cálculo verificable,
   los supuestos del ejercicio y la opinión atribuida. Desde cada vídeo que aporte
   o matice algo, enlazar la regla exacta. Para el contenido de contexto basta
   indicar su aportación sin promoverlo a regla.
3. Añadir a las reglas prioritarias un ejemplo resuelto y otro con datos insuficientes.
   En la revisión mensual de empresas, conservar la hipótesis inicial, el próximo
   dato que la pondrá a prueba y el resultado que se observó después.
