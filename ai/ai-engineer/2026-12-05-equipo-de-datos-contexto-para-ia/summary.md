---
title: "The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran"
date: 2026-12-05
type: meeting-summary
category: ai
tags: [ai-engineer, code-summit, datos, contexto, mcp, dbt, bigquery, agentes, fivetran]
status: final
source: "https://www.youtube.com/watch?v=jluFLznjXSo"
---

# The New Job of the Data Team Is Providing Context to AI

- George Fraser se presenta como de Fivetran y figura en el título.
- Publicación del 05/12/2026 en AI Engineer (AIE CODE Summit 2026). Duración: 27:21.
- Transcripción: `invest-ai-engineer-equipo-de-datos-contexto-para-ia.txt` (subtítulos automáticos en español; título y descripción en inglés).
- Temas: equipo de datos, contexto para agentes, MCP frente a pila de datos, esquema `agents`, datos no estructurados, demo de F1.

> Subtítulos automáticos en español sin etiquetas de hablante. El título y la descripción están en inglés. Hay una sola voz. Se conservan las marcas de tiempo y los errores de reconocimiento.

## Resumen ejecutivo

- Fraser, de Fivetran (fusionada con dbt Labs este año), sostiene que el trabajo del equipo de datos ya no es solo inteligencia de negocio: es dar contexto a la IA.
- Ramp, Stripe, DoorDash, OpenAI y Anthropic conectan sus agentes a la misma pila de datos que usaban para BI (almacén, dbt, Snowflake o BigQuery), no a los sistemas de origen.
- Critica el «enredo de MCP»: conectar el asistente a cada sistema de registro falla por datos sucios, lenguajes de consulta pobres y falta de uniones entre fuentes. MCP sirve para acciones o registros individuales, no para construir contexto.
- Propone dar al agente un mapa de la base de datos en el propio almacén: un esquema `agents` con una tabla `root` en markdown, «como un agents.md pero para bases de datos».
- Defiende usar índices vectoriales integrados en la base de datos para el dominio no estructurado y consultas híbridas en un solo sistema.
- Demuestra un analista de F1 montado en unas cinco horas con conectores escritos por un agente, dbt, vectorización incremental, un agente de Gemini y evaluaciones en CI.
- Concluye que el equipo de datos debe ser dueño del contexto y mantener las definiciones en código.

## Tesis de la charla

Fraser defiende que el contexto fiable para agentes sale de la pila de datos que la empresa ya modela y documenta; conectarlos a los sistemas de origen mediante MCP reproduce el trabajo de un analista navegando a mano por cada aplicación y no escala (04:15–05:30, 06:30–09:00).

## Técnicas y decisiones

- Describe el patrón común en Ramp, Stripe («Kai»), DoorDash («Vera»), OpenAI y Anthropic: replicar los datos, modelarlos y conectar el agente a esa pila (02:30–04:30).
- Compara la IA con un usuario más de la pila: mismas ventajas de unir fuentes, modelar y simplificar (04:30–05:45).
- Explica por qué MCP contra cada sistema falla: datos sin limpiar, SOQL, JQL, búsqueda de Slack y ausencia de uniones; deja MCP para acciones y lectura de registros recién actualizados (06:30–09:00).
- Describe la arquitectura interna de Fivetran: bot en Slack, Claude y agente de soporte autónomo conectados por un servidor MCP al almacén BigQuery con su modelo dbt de diez años (09:00–10:45).
- Propone un esquema `agents` con una tabla `root` que describe en markdown el resto de tablas, y en Fivetran usan los metadatos de Looker como fuente (10:45–12:30).
- Explica la complementariedad: los agentes interpretan preguntas abiertas y explican en lenguaje llano pero no recuerdan nada y son no deterministas; la base de datos recuerda y no hace nada más (12:30–13:45).
- Recomienda no comprar una base vectorial aparte: usar índices vectoriales de la plataforma y consultas híbridas (13:45–15:00).
- En la demo monta un analista de F1 con la API OpenF1, reglas y glosario de la web de F1, transcripciones de ruedas de prensa, dos conectores del SDK de Fivetran escritos por «Codex», BigQuery, modelos dbt que vectorizan de forma incremental, un agente de Gemini y evaluaciones de diez opciones en CI (15:00–19:45).
- Muestra consultas híbridas (búsqueda vectorial más predicado estructurado) y la estructura en tres esquemas: origen, normalizado y `agents` (19:45–21:30).
- Cierra pidiendo que el equipo de datos sea dueño del contexto y mantenga las definiciones en código, sin encerrarse en el jardín vallado de un proveedor (26:30–27:15).

## Cifras del hablante

| Cifra | Qué mide | Minuto |
| --- | --- | --- |
| Más de 10 años | Tiempo de Fivetran sirviendo a equipos de datos | 00:20–00:25 |
| Modelo dbt de 10 años | Antigüedad del modelo interno que sirve a BI y a los agentes | 10:15–10:30 |
| Unas 5 horas (2 + 3) | Tiempo que dice haber tardado en construir la demo, con una limpieza posterior | 21:25–21:45 |
| 30 tablas; 3 tablas | Tablas del esquema normalizado y del esquema `agents` en la demo | 21:00–21:30 |
| 10 opciones | Alternativas por pregunta en el conjunto de evaluación | 19:20–19:30 |

## Límites que reconoce

- Conectar el agente directamente a la base de datos sin mapa no da buenas respuestas; dice que ya lo intentaron y que hoy sale algo mejor pero sigue sin ser buen enfoque (10:30–11:00).
- El propio Fraser reconoce que no es una práctica cerrada: siguen experimentando con cuánta información dar al agente en el esquema `agents` (21:15–21:30).
- La demo no usa los datos internos de Fivetran por su extensión y porque exigiría explicarlos; usa datos públicos de F1 (14:45–15:05).
- La demo usó Gemini por comodidad en Google Cloud y sufrió problemas de conexión en directo (17:35–18:00, 22:30–23:15).
- Las cifras de tiempo son suyas y no hay medición de calidad frente a otro enfoque en la charla (21:25–21:45).

## Advertencias sobre la transcripción

- «FiveTran» aparece como variante de Fivetran en los subtítulos.
- «DBT» se ha normalizado como dbt en el cuerpo.
- «Kai» (03:05–03:20) se cita como suena; Fraser dice haber notado allí que es un acrónimo.
- «Lance Stroll» y «Charles Leclerc» (24:45, 25:50) son los pilotos que nombra en la demo.
- «por yo me refiero a mi amigo Codex» (16:30–16:40) se conserva como atribución del ponente.

[Programa oficial de AI Engineer Code Summit 2026](https://ai.engineer/code/2026/schedule)
