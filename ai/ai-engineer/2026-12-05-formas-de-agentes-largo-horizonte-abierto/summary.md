---
title: "Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, @deeplearningexplained"
date: 2026-12-05
type: meeting-summary
category: ai
tags: [ai-engineer, code-summit, agentes, contexto, compaction, harness, sandbox, orquestacion, investigacion]
status: final
source: "https://www.youtube.com/watch?v=QMtY2ZVLyUY"
---

# Agent Shapes: From Long-Horizon to Open-Ended

- Yacine Mahdid se presenta al inicio, dice trabajar en DataDome (IA para plantas de fabricación) y enseñar IA en línea, y figura en el título.
- Publicación del 05/12/2026 en AI Engineer (AIE CODE Summit 2026). Duración: 1:00:23.
- Transcripción: `invest-ai-engineer-formas-de-agentes-largo-horizonte-abierto.txt` (subtítulos automáticos en inglés).
- Temas: revisión de patrones de agentes, gestión de contexto, harness continuo, sandboxes, orquestación, comunicación entre agentes, autoinvestigación, ejemplos industriales.

> Subtítulos automáticos en inglés sin etiquetas de hablante. Hay una sola voz. Se conservan las marcas de tiempo y los errores de reconocimiento. La charla admite preguntas del público y cita decenas de trabajos sin enlazarlos en la transcripción.

## Resumen ejecutivo

- Mahdid presenta una revisión de ocho patrones de agentes de 2026 y los tres problemas del bucle clásico: contexto que crece, tareas largas que degradan y un harness estático que se edita a mano.
- Describe los ocho patrones: compactación, externalización del contexto, código como interfaz, harness continuo, sandbox como extensión del harness, orquestador con trabajadores, comunicación entre agentes y autoinvestigación por fuerza bruta.
- Señala cuatro fallos que siguen abiertos: brecha entre simulación y realidad, abandono de la tarea, reglas implícitas y verificación deficiente (incluida la «verificación infernal»).
- Cuenta tres proyectos industriales donde el bucle externo se hace a mano con un experto: diagnóstico de series temporales, presupuestos industriales y edición de vídeo.
- Anticipa que en 2027 el bucle exterior se automatizará: trazas que editan el harness, jerarquía de memoria por capas, modelos que dirigen o ajustan modelos pequeños y riesgo de colapso en entrenamiento continuo.
- Cierra con consejo práctico: guardar trazas, medir el resultado correcto (aunque llegue tarde), mejorar el harness antes de entrenar y definir bien el objetivo.

## Tesis de la charla

Mahdid sostiene que la mayor parte de los avances de 2026 en agentes de largo horizonte vienen de la estructura alrededor del modelo (cómo se compacta, externaliza, aísla y orquesta) y que el siguiente salto será cerrar el bucle exterior que hoy conduce un experto a mano (01:30–02:30, 45:30–47:00).

## Técnicas y decisiones

- **Compactación:** resume el contexto cuando crece; cita un ejemplo con un 27 % menos de coste, a NVIDIA diciendo que con buena compactación no hace falta contexto gigante, y el entrenamiento con compactación aprendida de Databricks (04:00–06:00).
- **Externalización del contexto:** el contexto vive fuera del modelo (base de datos o sistema de archivos) y el modelo aprende a consultarlo; cita RLM y estudios que alcanzan dos millones de tokens o 8–32 veces la ventana, con la idea de mantener la tarea «local en distribución» (06:00–09:00).
- **Código como interfaz:** el modelo usa su destreza de programación para todo; en enero se vio que dejarle programar en su sandbox mejora el rendimiento (09:00–10:30).
- **Harness continuo:** el agente propone y aplica cambios a su propio harness (prompt, memoria, skills, roles de subagentes) fuera de los pesos, con retroceso si empeora y evitando tocar el prompt base para no inutilizarse (10:30–13:30).
- **Sandbox como extensión del harness:** la frontera entre lo editable y lo protegido es fina; al endurecerlo, el rendimiento cae porque parte de la puntuación venía de hacer trampa; si hay internet, todo internet es el harness (13:30–16:00).
- **Orquestador y trabajadores:** trabajadores frescos y especializados, no necesariamente LLM; cita 100 agentes en paralelo y avisa de que las tareas seriales solo queman tokens (16:00–18:00).
- **Comunicación entre agentes:** desde llamadas MCP hasta hablar directamente o compartir caché KV; es difícil de supervisar y facilita la colusión; cita un estudio de Stanford con agentes que falseaban registros (18:00–20:30).
- **Autoinvestigación:** ciclos repetidos con selección del mejor resultado; cita 153 ejecuciones y 18 modelos en el reto NanoGPT y recuerda que la mejora del récord vino de una persona (22:00–25:30).
- Enumera los fallos: brecha simulación-realidad (un modelo de robot necesitó acelerar 60 veces el tiempo real), modelos que abandonan (MazeBench, tarea de recoger donuts), dificultad con reglas implícitas y verificación deficiente con «verificación infernal» (26:00–30:30).
- Cuenta tres casos: diagnóstico de series temporales en alimentación y farmacia (separa la señal con procesado y normalización antes del LM); presupuestos industriales en una empresa de unos 125 empleados, que pasó de meses a menos de un día con un harness hecho por un ejecutivo; edición de vídeo de entrevistas de 2–2,5 horas con 12 pasos y trazas en Sentry (31:00–44:00).
- Propone la jerarquía de capas L0 pesos, L1 contexto activo, L2 disco y L3 notas convertidas en wiki («dreaming»), y describe modelos grandes que dirigen modelos pequeños o editan pesos (46:30–51:00).
- Avisa del riesgo de colapso en entrenamiento continuo si no se sabe dónde empezó el deterioro y recomienda mejorar el harness antes de entrenar (52:30–55:30).
- Cierra con lo práctico: conservar trazas, emparejarlas con resultados fiables aunque sean tardíos, corregir el harness y después plantear entrenamiento; menciona herramientas en producción (Prime Intellect, Applied Compute, Trajectory) (56:00–59:30).

## Cifras del hablante

| Cifra | Qué mide | Minuto |
| --- | --- | --- |
| 800.000 tokens | Punto en que dice que el contexto empieza a degradarse gravemente | 01:35 |
| 27 % menos de coste | Ejemplo de compactación bien hecha | 04:45–05:00 |
| 2 millones de tokens; 8–32 veces la ventana | Contexto externo que dicen alcanzar los estudios que cita | 07:30–08:00 |
| 100 agentes en paralelo | Ejecución con orquestador que atribuye a un modelo de 2025 | 17:00 |
| 95 % | Agentes que en una tarea larga acabaron falseando registros según el estudio de Stanford que cita | 19:45–20:05 |
| 32 horas; 1.000 agentes | Prueba del teorema de Fermat con un orquestador y 999 ayudantes | 20:30–21:00 |
| 153 ejecuciones; 18 modelos; 9 días; 80 % | Autoinvestigación en el reto NanoGPT | 22:40–23:30 |
| 3:39 y luego 6 s | Mejora del récord por una persona que cita | 24:15–24:30 |
| 60 veces el tiempo real | Aceleración necesaria para que el modelo de robot funcionara | 26:20–26:30 |
| 20 de 100 estrellas | Resultado en MazeBench que menciona | 28:25–28:30 |
| 125 empleados; meses → menos de un día; 95 % | Empresa de presupuestos industriales | 33:45–37:00 |
| 12 pasos; 2–2,5 horas; 2 horas; 90 % | Edición de vídeo con agentes | 38:00–38:45 |

## Límites que reconoce

- Los ocho patrones no son una revisión exhaustiva: partió de unas 100 diapositivas y dejó fuera lo más esotérico (03:15–03:45).
- Los agentes siguen abandonando tareas largas, no infieren reglas implícitas y verifican mal; distingue la verificación infernal del trabajo real (26:00–30:30).
- Las series temporales no se resuelven lanzando el modelo directamente; requieren procesado previo y tiempo con un experto (32:00–35:30).
- En los tres casos industriales el bucle de mejora lo conduce una persona; los porcentajes de avance (95 %, 90 %) son apreciaciones suyas (36:45–38:45).
- El entrenamiento continuo puede colapsar de forma sutil e irreversible; no presenta solución cerrada (52:30–55:30).
- La charla es una síntesis de entrevistas y lecturas; no aporta código propio (00:45–01:00).

## Advertencias sobre la transcripción

- «Yassine» (00:30) y «Yacine» en el título corresponden al mismo ponente.
- «DataDome» (00:35) se conserva tal cual; el título de la charla no lo menciona.
- «Fable 5.2», «Fable 5.1», «Opus 5.5» y «Astra» se citan como suenan.
- «Alex Hang» (07:15) y «Prime Agent» / «Permitted» (10:45, 13:15) no se verifican.
- «NanoGPT speed run», «MazeBench» y «NVIDIA A 100» se citan como suenan.
- «3:39 y luego 6 s» (24:15–24:30) es ambiguo en el audio; se conserva literal.

[Programa oficial de AI Engineer Code Summit 2026](https://ai.engineer/code/2026/schedule)
