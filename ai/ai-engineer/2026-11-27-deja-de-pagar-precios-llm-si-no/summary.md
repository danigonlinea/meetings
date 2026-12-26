---
title: "Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean"
date: 2026-11-27
type: meeting-summary
category: ai
tags: [ai-engineer, code-summit, jev, glean, modelos-de-decision, evaluacion, seguridad, enrutado]
status: final
source: "https://www.youtube.com/watch?v=K5_ST-kMrvY"
---

# Stop Paying LLM Prices for Yes-or-No Answers

- Chinmay Goyal se presenta como ingeniero de producto de Glean Assistant y figura en el título.
- Publicación del 27/11/2026 en AI Engineer (AIE CODE Summit 2026). Duración: 16:04.
- Transcripción: `invest-ai-engineer-deja-de-pagar-precios-llm-si-no.txt` (subtítulos automáticos en inglés).
- Temas: modelos de decisión, Jev, clasificación de consultas, enrutado de expertos, sugerencias, juez de citas, seguridad.

> Subtítulos automáticos en inglés sin etiquetas de hablante. Hay una sola voz. Se conservan las marcas de tiempo y los errores de reconocimiento («Clean» por Glean, «Jeff» por Jev).

## Resumen ejecutivo

- Goyal sostiene que la mayoría de pasos de un producto de IA son decisiones acotadas, no generación: clasificar intención, enrutar a un experto, ordenar sugerencias, comprobar una cita.
- Glean cambió esos pasos a Jev, un modelo de decisión de TypeSafe, y describe el método de evaluación: conjunto dorado por función, dos semanas de uso interno, retroalimentación y pruebas A/B con clientes.
- En clasificación de consultas, Jev casi duplica la calidad de Llama base y alcanza el 90 % de la calidad de un Llama ajustado, sin recopilar datos ni entrenar.
- En enrutado de expertos reduce la latencia unas 8 veces; en sugerencias de seguimiento cumple el límite de tiempo en el 99,2 % de los casos frente a casi el 90 % de un LLM general, con cero salidas inválidas.
- En el juez de citas, Jev fue consistente en 28 o 30 casos salvo una ejecución, frente a la variabilidad de un LLM; en seguridad, sustituyó un clasificador desplegado en GPUs T4 por cliente y subió el recuerdo del 31,5 % al 90,2 %.
- Cierra con una regla: si la salida se puede listar de antemano, usa un modelo de decisión; si no, un LLM generativo; el ajuste fino solo si las etiquetas son estables y el volumen alto.

## Tesis de la charla

Goyal defiende que Jev ocupa el hueco entre un LLM general (caro y lento) y un clasificador ajustado (requiere datos, cómputo y reentrenamiento cuando cambia la taxonomía): permite cambiar el prompt cuando cambia el espacio de decisión sin volver a entrenar (00:45–02:00).

## Técnicas y decisiones

- Enmarca los pasos acotados: clasificación de intención, ordenar una sugerencia entre n, validar una cita y enrutar a un experto o modelo (00:20–01:00).
- Describe el proceso de despliegue en Glean: conjunto de evaluación dorado en cada punto con IA, dos semanas de uso interno con unos 1.500 empleados, retroalimentación y A/B con clientes (02:15–03:05).
- Clasificación de consultas: prueba Llama de código abierto, Jev y Llama ajustado en sus GPUs; elige Jev como mejor opción sin entrenamiento (03:05–04:30).
- Enrutado de expertos: test con N expertos y alta precisión con Jev; acepta la complejidad de infraestructura porque compensa por la latencia (04:30–05:30).
- Sugerencias de seguimiento (sistema «Q»): 10–15 fuentes generan sugerencias; un clasificador las ordena con la consulta, la respuesta y el contexto. Con Jev obtienen probabilidades por opción y umbrales que se ajustan por despliegue de cliente (05:30–09:30).
- Juez de citas en la evaluación: comprueban si el documento citado sostiene la afirmación; Jev aporta latencia y coste menores y resultados repetibles, lo que evita repetir cada par entrada-salida (09:45–11:30).
- Seguridad: fase de alto recuerdo y fase final con LLM; sustituye un clasificador desplegado en GPU T4 por cliente (Glean es multiinquilino por instancia) y libera a ingenieros de su mantenimiento (12:30–14:20).
- Regla de decisión final: salida listable de antemano → modelo de decisión; texto libre → LLM; etiquetas estables y volumen alto → ajuste fino; etiquetas cambiantes → Jev; texto dinámico → enfoque híbrido (14:45–15:25).

## Cifras del hablante

| Cifra | Qué mide | Minuto |
| --- | --- | --- |
| Unos 1.500 empleados | Uso interno para probar cambios antes de clientes | 02:55 |
| Casi el doble de calidad que Llama base; 90 % de un Llama ajustado | Clasificación de consultas | 03:50–04:05 |
| Casi 8 veces menos latencia | Enrutado de expertos con Jev | 05:15 |
| 10–15 fuentes de sugerencias | Origen de las sugerencias que ordena el sistema Q | 06:10–06:20 |
| Límite de 1,5–2 segundos | Presupuesto de tiempo para generar sugerencias | 07:05–07:10 |
| 99,2 % frente a casi 90 % | Sugerencias dentro del límite con Jev frente a LLM general | 07:25–07:40 |
| Casi 90 % frente a cero | Sugerencias válidas con LLM general frente a Jev | 08:00–08:35 |
| 28 o 30 casos, una ejecución distinta | Repetibilidad del juez de citas | 11:05–11:15 |
| 5x o 6x de productividad; 300–500 ingenieros | Impacto que atribuye a acelerar la evaluación | 11:30–12:20 |
| 31,5 % → 90,2 % | Recuerdo de la fase de seguridad al sustituir el clasificador | 13:45–13:55 |
| Más del 50 % de ahorro | Coste de recursos y de ingeniería en seguridad | 14:15–14:20 |

## Límites que reconoce

- Jev no genera texto; las salidas tienen que poder listarse de antemano (01:15–01:25, 14:45–15:00).
- El ajuste fino sigue teniendo sentido si las etiquetas son estables y el volumen alto, algo que dice que hoy es raro (15:00–15:15).
- La comparación de calidad es de su banco de pruebas, no de un estándar externo; la ganancia en enrutado exigió cambiar infraestructura (04:50–05:30).
- El coste citado en seguridad es solo de recursos; el ahorro en ingeniería no lo cuantifica (14:00–14:15).
- Los umbrales se ajustan por cliente con un sistema que describe como de autoaprendizaje, sin detallar su funcionamiento (09:15–09:30).

## Advertencias sobre la transcripción

- «Clean» (00:00 y otras) corresponde a Glean, confirmado por el título.
- «Jeff» y «Jev» alternan; se ha normalizado a Jev.
- «virtue classifier» (13:00–13:30) no está verificado; se conserva tal cual.
- «algo como digamos Luna» (11:05) se conserva como suena; no se identifica el modelo.
- «Luna»/«LLM» en 11:05 y «T4 GPUs» en 13:00 se citan como aparecen.

[Programa oficial de AI Engineer Code Summit 2026](https://ai.engineer/code/2026/schedule)
