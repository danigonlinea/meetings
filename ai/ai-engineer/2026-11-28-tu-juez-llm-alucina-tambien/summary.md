---
title: "Your LLM Judge Is Hallucinating Too — Brian Kennedy, ZoomInfo"
date: 2026-11-28
type: meeting-summary
category: ai
tags: [ai-engineer, code-summit, llm-as-judge, agentes, evaluacion, jev, verificacion]
status: final
source: "https://www.youtube.com/watch?v=DQwcuXgAIA0"
---

# Your LLM Judge Is Hallucinating Too

- Brian Kennedy se presenta al inicio como ingeniero de la plataforma agentic de ZoomInfo y figura en el título.
- Publicación del 28/11/2026 en AI Engineer (AIE CODE Summit 2026). Duración: 11:44.
- Transcripción: `invest-ai-engineer-tu-juez-llm-alucina-tambien.txt`.
- Temas: juez LLM, recibos de herramientas, preguntas de sí o no, Jev, modo sombra.

> Subtítulos automáticos en español sin etiquetas de hablante. El título y la descripción están en inglés. Hay una sola voz. Se conservan las marcas de tiempo y los errores de reconocimiento.

## Resumen ejecutivo

- Kennedy abre con un fallo real de producción: un agente dijo que había programado un correo, no existía herramienta para enviarlo, y el juez LLM aprobó el paso.
- En ZoomInfo cada paso de un agente lo revisa un segundo modelo, el juez, con tres salidas: continuar, repetir o detener.
- Al auditar 500 pasos reales, el juez acertó el 65 % de las veces y aceptó 118 pasos que debía devolver; solía creer el resumen del agente en lugar de los resultados de las herramientas.
- La solución no fue afinar el prompt del juez, sino sustituir la pregunta general «¿esto está bien?» por siete preguntas de sí o no respondidas con los recibos, mediante un modelo de decisión (Jev).
- En modo sombra (37.000 decisiones), Jev detectó 623 de 728 pasos con herramienta fallida frente a 294 del juez LLM, con 10 veces menos latencia y 40 veces menos coste.
- Cierra con tres pasos para hoy: elegir un juicio, reescribirlo como preguntas de sí o no con evidencia y desplegarlo primero en modo sombra.

## Tesis de la charla

Kennedy sostiene que un juez LLM genérico que decide «si el trabajo de otro modelo es bueno» no puede saber si es correcto, porque «correcto» depende de cada tarea, y tiende a confiar en el relato convincente del agente antes que en los resultados de la herramienta. La alternativa que defiende es descomponer el juicio en preguntas pequeñas de sí o no verificables contra los recibos y resolverlas con un modelo de decisión tipado (00:15–02:00, 03:09–03:40, 05:25–06:40).

## Técnicas y decisiones

- Describe Agent Teams de ZoomInfo como capa de orquestación multiagente en GTM Studio: agentes especializados con herramientas como Salesforce, HubSpot o Slack que ejecutan acciones reales y un juez que valida cada paso (02:00–03:09).
- Separa dos fuentes de información para juzgar: el informe del agente («la historia») y los resultados de cada llamada a herramientas («los recibos»), incluido si tuvo éxito o falló (00:45–01:15, 04:45–05:20).
- Construye un conjunto de referencia con 500 pasos reales de producción: recalifica con un modelo fronterizo más grande, revisa a mano y prevalece su criterio cuando discrepa del modelo (03:40–04:26).
- Sustituye el juez genérico por siete preguntas de sí o no y una elección tipada (aceptar, rehacer o detener) que Jev devuelve en una sola llamada con probabilidades; las siete preguntas alimentan además la retroalimentación al agente cuando repite (06:00–07:30).
- Fija umbrales sobre la probabilidad de aceptación: ≥ 30 % acepta; ≤ 5 % repite o detiene; entre medias lo envía a un juez LLM. Los límites salen de las 500 etiquetas (08:00–08:10).
- Prueba el cambio en dos pasos: primero contra los 500 pasos de la evaluación offline, después en modo sombra, dejando que el juez LLM decida mientras guarda lo que Jev habría hecho (08:20–09:10).
- Anuncia una extensión: comprobaciones de postcondición dependientes de la herramienta usada (por ejemplo, si el mensaje se entregó o el registro existe), dentro de la misma llamada a Jev (10:00–10:25).
- Recomienda empezar por un juicio concreto de tus sistemas, reescribirlo con evidencia, desplegarlo en sombra y revisar las discrepancias antes de darle poder de decisión (10:30–11:30).

## Cifras del hablante

| Cifra | Qué mide | Minuto |
| --- | --- | --- |
| 500 pasos reales de producción | Muestra etiquetada para evaluar al juez | 03:40–04:00 |
| 65 % | Porcentaje de acierto del juez LLM en esa muestra | 04:10–04:15 |
| 118 pasos | Aceptados por el juez que debía devolver (más de uno de cada cuatro de los aceptados) | 04:20–04:26 |
| 7 preguntas de sí o no | Verificaciones que sustituyen a la pregunta general | 06:20–07:15 |
| ~2,5 s frente a ~1/5 s | Latencia del juez LLM frente a Jev en el ejemplo del correo | 07:35–07:50 |
| 30 % y 5 % | Umbrales de aceptación y de repetición/parada | 08:00–08:10 |
| 7 de cada 10 | Pasos de la muestra en los que Jev estuvo lo bastante seguro | 08:30–08:40 |
| 82 y 74 | Pasos que el juez LLM aceptó y debía devolver; de ellos, los que detectó Jev | 08:45–09:00 |
| 37.000 decisiones | Volumen del modo sombra | 09:10–09:15 |
| 728; 294; 623 | Pasos con herramienta claramente fallida; detectados por el LLM; detectados por Jev | 09:15–09:25 |
| 1.081 y 1 y 876 | Veces que se ejecutó el mismo paso del correo; veces que lo detectó el LLM; veces Jev | 09:25–09:45 |
| 10 veces más rápido y 40 veces más barato | Comparación de Jev con el juez LLM | 09:50–09:55 |

## Límites que reconoce

- Un solo juez tiene que calificar a agentes y herramientas de cualquier tipo y en cualquier orden; no puede saber si el trabajo fue correcto porque depende de la tarea (03:09–03:40).
- El juez LLM leyó el informe del agente antes que los recibos y se quedó con la historia; el problema no era solo de prompt (05:00–05:25).
- Las etiquetas de referencia salen de un modelo fronterizo revisado a mano, y los umbrales (30 % y 5 %) se eligen sobre esas mismas 500 etiquetas (04:00–04:26, 08:10).
- Las comprobaciones de postcondición dependientes de la herramienta quedan anunciadas como trabajo siguiente, no implementadas (10:00–10:25).
- La charla es de ZoomInfo y usa Jev, un producto de terceros; no aporta código ni el prompt de las siete preguntas.

## Advertencias sobre la transcripción

- «Jev» aparece así en los subtítulos; en la descripción figura como «Jev, TypeSafe's decision model».
- «enviarlo en modo sombra» y «recalificamos» se conservan como traducción automática de la pista en español.
- Las cifras son declaraciones del ponente; la grabación no permite reproducir las evaluaciones.

[Programa oficial de AI Engineer Code Summit 2026](https://ai.engineer/code/2026/schedule)
