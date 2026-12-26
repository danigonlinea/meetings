---
title: "Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday"
date: 2026-11-28
type: meeting-summary
category: ai
tags: [ai-engineer, code-summit, jev, system-one, autocompletado, workday, duckdb, modelos-de-decision]
status: final
source: "https://www.youtube.com/watch?v=5hhlNHRVxB4"
---

# Autocomplete for Actions: System One from the UI to the DB

- Scott Roberts se presenta como de Workday y figura en el título.
- Publicación del 28/11/2026 en AI Engineer (AIE CODE Summit 2026). Duración: 12:26.
- Transcripción: `invest-ai-engineer-autocompletar-acciones-sistema-uno.txt` (subtítulos automáticos en inglés).
- Temas: modelos de decisión, Jev, autocompletado de acciones, interfaz generada por intención, filtrado de currículums en SQL.

> Subtítulos automáticos en inglés sin etiquetas de hablante. Hay una sola voz. Se conservan las marcas de tiempo y los errores de reconocimiento.

## Resumen ejecutivo

- Roberts presenta los experimentos de Workday con Jev para tareas de RR. HH. y finanzas, con más de 11.000 organizaciones como clientes.
- Parte de dos tipos de petición: acciones rápidas (ver la nómina, pedir un día libre) y análisis de muchos datos (cribar currículums). Un bucle agéntico con LLM en cada paso es lento, caro y desproporcionado para las primeras.
- Propone usar modelos de decisión (Jev) con tres primitivas: probabilidad, categorías y puntuación ordenada.
- En interfaz, usa Jev para predecir la intención mientras el usuario escribe y renderizar una tarjeta de acción; cada tarjeta la diseña el equipo de dominio y pasa una evaluación antes de publicarse.
- En selección de personal, sustituye el pipeline de embeddings, base vectorial y reranker por una función de Jev dentro de una consulta SQL sobre DuckDB.
- Aclara que los datos de las demos son sintéticos y que estas funciones no estaban en producción.

## Tesis de la charla

Roberts sostiene que muchos pasos de un producto con IA son decisiones acotadas que no necesitan un LLM generativo: un modelo de decisión rápido y barato basta si la pregunta está bien acotada. Jev le sirvió «fuera de la caja», sin conjunto de entrenamiento, a diferencia de los clasificadores que describe (02:00–03:30).

## Técnicas y decisiones

- Describe el bucle agéntico habitual (petición, decisión, herramientas, juicio) y sus dos problemas: «demasiada inteligencia» (pensamiento lento y caro en cada paso) y herramienta inadecuada (01:00–02:00).
- Resume las primitivas de Jev como un condicional: probabilidad de sí/no, clasificación en categorías y puntuación ordenada (02:00–02:45).
- Compara con clasificadores clásicos, que exigen datos de referencia, entrenamiento e iteración; con Jev pregunta y obtiene respuesta. Ejemplo: «¿es un pez una mascota?» da 50/50 y mejora al añadir contexto («en una pecera» sí, «en el plato» no) en 20 ms (02:45–04:15).
- Autocompletado de acciones: en vez de predecir la pregunta, predice la intención y muestra una tarjeta con la acción (pedir vacaciones, ver la nómina, reservar reunión, buscar a una persona) mientras el usuario escribe (04:30–07:00).
- Bajo el capó: Jev elige la tarjeta y el equipo responsable define las preguntas para rellenarla; antes de publicar una tarjeta comprueban que no choca con otras y evalúan la elección de tarjeta frente a la alternativa de seguir conversando (07:00–08:20).
- Cribado de currículums: elimina embeddings, base vectorial y reranker; carga los currículums en DuckDB y aplica una función que llama a Jev para puntuar cada registro, ordenando por probabilidad (08:20–10:15).
- Prueba adversarial: con la pregunta «¿está cualificado para fontanería?» los currículums con la palabra «pipeline» reciben probabilidades muy bajas, lo que descarta la coincidencia léxica (10:30–11:00).

## Cifras del hablante

| Cifra | Qué mide | Minuto |
| --- | --- | --- |
| Más de 11.000 organizaciones | Clientes de Workday | 00:30 |
| 20 milisegundos | Tiempo para volver a preguntar a Jev con más contexto | 04:05 |
| 50/50 | Probabilidad de «¿es un pez una mascota?» sin contexto | 03:55 |
| Unos 20 dólares por millón de juicios | Coste que cita para Jev | 07:25–07:30 |
| 7 tarjetas más chat | Tarjetas evaluadas y opción de seguir conversando | 08:15 |
| 96 % de precisión | Evaluación de elección de tarjeta | 08:20 |
| 117 registros en 2,3 segundos | Consulta SQL con Jev sobre currículums sintéticos | 11:05–11:10 |

## Límites que reconoce

- Las demos usan datos sintéticos, no datos reales de clientes, y no estaban en producción; «puede que lo estén o no en el futuro», por indicación de su equipo legal (04:30–04:45).
- El ejemplo del pez muestra que la pregunta sola puede quedar en 50/50 y necesita más contexto (03:50–04:15).
- El coste y la latencia citados son de sus experimentos; no presenta datos de carga en producción.
- La evaluación de tarjetas (96 %) es sobre su conjunto inicial de siete tarjetas (08:10–08:25).

## Advertencias sobre la transcripción

- «Quinn reranker» (09:00–09:05) se conserva tal cual; probablemente se refiere a Cohere Rerank, sin verificar.
- «Jev» aparece como nombre del modelo de decisión; la descripción lo atribuye a TypeSafe.
- El audio es en inglés; los nombres propios de las demos («Logan McNeal», «Ashanti») se transcriben como suenan.

[Programa oficial de AI Engineer Code Summit 2026](https://ai.engineer/code/2026/schedule)
