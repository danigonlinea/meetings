---
title: "Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare"
date: 2026-11-27
type: meeting-summary
category: ai
tags: [ai-engineer, code-summit, cloudflare, workers-ai, system-one, modelos-de-decision, clef, cleric]
status: final
source: "https://www.youtube.com/watch?v=cYcYfM9Mvwo"
---

# Why Cloudflare Became a Neolab

- Michelle Chen se presenta al inicio como gerente de grupo de producto en Cloudflare (Workers AI, AI Search, AI Gateway) y figura en el título.
- Publicación del 27/11/2026 en AI Engineer (AIE CODE Summit 2026). Duración: 20:05.
- Transcripción: `invest-ai-engineer-por-que-cloudflare-es-un-neolab.txt` (subtítulos automáticos en español; título y descripción en inglés).
- Temas: historia de Cloudflare, Workers AI, modelos de sistema uno, Jev, Clef, Cleric, modelos de extracción.

> Subtítulos automáticos en español sin etiquetas de hablante. El título y la descripción están en inglés. Hay una sola voz. Se conservan las marcas de tiempo y los errores de reconocimiento.

## Resumen ejecutivo

- Chen repasa la historia de Cloudflare (16 años, nacida como CDN) para explicar por qué acabó entrenando modelos de sistema uno.
- En 2023 lanzó Workers AI con GPUs en el borde partiendo de que los modelos serían pequeños y la latencia de red importaría; ocurrió lo contrario, con modelos de hasta billones de parámetros que pasó a servir en marzo de 2026.
- Cuando TypeSafe lanzó Jev y los modelos de sistema uno en septiembre de 2026, Cloudflare decidió construir su propia versión porque Jev era de código cerrado.
- Empezó a experimentar el 18 de septiembre, tres días después del lanzamiento de Jev, entrenó durante un fin de semana de 48 horas y lanzó Clef; tres semanas después llegó Cleric, un modelo de extracción de datos no estructurados.
- En la demo de depuración de una compilación de CI con 40 herramientas, el enfoque híbrido hizo 6 llamadas a LLM frente a 1 y 40.000 tokens frente a 1.800, con la misma respuesta.
- Chen enmarca la decisión como «convertirse en neolab»: poder crear el modelo que falta cuando el de fuera es cerrado o no encaja con la infraestructura.

## Tesis de la charla

Chen sostiene que la infraestructura distribuida de Cloudflare y los modelos de decisión de sistema uno encajan: la hipótesis de 2023 (modelos pequeños y latencia de red) falló a corto plazo, pero los modelos de decisión la recuperan al quitar carga a los LLM grandes. Ser «neolab» es la forma de completar la pieza que faltaba sin depender de modelos cerrados (07:00–09:30, 13:00–13:45).

## Técnicas y decisiones

- Recorre la evolución: CDN en 2010, Workers en 2017 (funciones sin servidor con arranque en milisegundos frente a segundos de las máquinas virtuales), Durable Objects, contenedores en 2025, y almacenamiento KV, R2 y D1 (01:45–04:10).
- En 2023 añade GPUs a la red con Workers AI y apuesta por modelos pequeños en el borde; reconoce que la escala fue hacia modelos mayores (7.000 millones → 3 billones de parámetros) (04:15–06:00).
- Sirve modelos grandes sin servidor desde marzo de 2026 (Kimi, GLM, DeepSeek) para completar la narrativa de «nube de agentes» (06:00–07:15).
- Tras el lanzamiento de Jev el 15 de septiembre, empieza a experimentar el 18, delibera una semana, entrena un fin de semana de 48 horas y publica Clef, un modelo de decisión rápido y barato para que los agentes actúen sin esperar a un LLM (09:35–11:15).
- Publica Cleric, modelo de extracción de una pasada que convierte texto o imágenes no estructurados en JSON con valores definidos (11:30–12:45).
- En la demo de CI: Clef Flash elige 10 de 40 herramientas, Cleric extrae el número de PR y las líneas de error de los registros, y el LLM solo actúa al final (14:15–15:55).
- Cita casos de uso que ve en clientes: enrutadores, detección de fraude, spam y phishing, y extracción de páginas web y tickets de soporte (18:00–18:30).

## Cifras del hablante

| Cifra | Qué mide | Minuto |
| --- | --- | --- |
| 16 años; 2010 | Antigüedad de Cloudflare y año de su infraestructura propia | 01:30–02:15 |
| 7.000 millones → 3 billones de parámetros | Escala de los modelos de vanguardia en 2023 y después | 05:05–05:30 |
| 15 y 18 de septiembre | Lanzamiento de Jev y comienzo de los experimentos de Cloudflare | 09:35–09:50 |
| 48 horas; cuatro modelos en tres semanas | Entrenamiento de fin de semana y ritmo de lanzamientos | 10:15–10:30, 11:45–11:55 |
| 40 herramientas → 10 | Herramientas disponibles y elegidas por Clef Flash en la demo | 14:10–15:00 |
| 6 llamadas a LLM frente a 1; 40.000 tokens frente a 1.800 | Coste de la demo con LLM frente al enfoque híbrido | 16:50–17:00 |
| 9,2 s frente a 17,2 s; 72 % menos coste; 94 % menos tokens | Resultado que cita para la demo | 17:05–17:30 |

## Límites que reconoce

- La hipótesis inicial de Workers AI (modelos más pequeños) no se cumplió; pivotaron a servir modelos grandes (05:00–06:15).
- Entrar a servir modelos grandes en marzo de 2026 era tarde y no encajaba con su historia de infraestructura; lo justifica por la plataforma de desarrolladores (06:15–06:45).
- Jev era de código cerrado y no podían alojarlo; por eso construyeron su propia versión (09:35–09:50).
- La demo se hizo en vivo con el Wi-Fi de la conferencia y con un patrón de uso diurno de Workers AI; ella misma advierte que es ilustrativa y que las cifras de tiempo varían (16:00–17:10).
- La charla no detalla datos de entrenamiento, arquitectura ni coste de Clef y Cleric.

## Advertencias sobre la transcripción

- «Clef» y «Cleric» aparecen así en la transcripción y coinciden con la descripción del vídeo.
- «Pi Durable» (14:15) se conserva literal; no se identifica con certeza.
- «Kimi», «GLM» y «DeepSeek» se citan como suenan; la descripción no los nombra.
- «TypeSafe» aparece como «TypeSafe» en la descripción del vídeo.

[Programa oficial de AI Engineer Code Summit 2026](https://ai.engineer/code/2026/schedule)
