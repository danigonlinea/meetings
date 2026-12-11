---
title: "Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro"
date: 2026-12-11
type: meeting-summary
category: ai
tags: [ai-engineer, code-summit, kiro, agentes-de-codigo, pruebas, revision]
status: final
source: "https://www.youtube.com/watch?v=dhlpFrzDyoU"
---

# Ship More as a Team of One with Kiro Crew

- Doug Clauson, de Kiro, figura como ponente en el título y el programa de AI Engineer Code Summit 2026.
- Publicación del 11 de diciembre en AI Engineer. Duración de 18:38.
- Transcripción original en inglés en `invest-ai-engineer-kiro-crew-equipo-una-persona.txt`.

> Subtítulos automáticos con marcas de tiempo y sin etiquetas de voz. La atribución a Clauson se infiere del título, el programa y la continuidad de la exposición.

## Resumen ejecutivo

- Clauson relata cómo su equipo cambió la forma de trabajar al incorporar agentes de código.
- Empezaron guiando sesiones de una en una y luego probaron sesiones simultáneas. La atención del desarrollador limitaba cuántas podía sostener.
- Añadieron convenciones persistentes, tareas programadas y un entorno remoto. Eso redujo parte de la coordinación manual.
- Los flujos fijos funcionaban con tareas conocidas y requerían intervención cuando el alcance cambiaba.
- Ultra Mode introduce un agente que coordina el trabajo de otros. Clauson lo presenta como una función preliminar de Kiro Crew.
- El equipo clasifica los comentarios de revisión según si deben bloquear la integración. Así busca evitar ciclos de correcciones menores.
- Revisa la evidencia del proceso y vuelve a comprobar los recorridos básicos de la aplicación antes de publicar, desde una instalación limpia.
- Clauson pide enseñar a los agentes a eliminar complejidad y aplicar la misma disciplina a las decisiones de producto.

## Tesis de la charla

Clauson sostiene que el siguiente límite suele estar en el proceso humano que rodea al agente. Si cada tarea espera que una persona le indique cómo continuar, acelerar la generación de código tiene un efecto limitado. Pasar de sesiones individuales a flujos con memoria, comprobaciones y responsables de resolver bloqueos cambia esa relación (00:12–03:09, 06:55–11:19).

## Técnicas y decisiones

- Empieza por explicar Kiro como entorno de programación con agentes y Kiro Crew como una herramienta abierta surgida de un proyecto interno. Describe qué aprendieron al construir Crew con el propio producto (03:09–06:55).
- Registra convenciones para que una sesión nueva sepa cómo trabajar. Programa tareas repetibles y usa un entorno remoto para que el trabajo siga cuando el desarrollador cierra el portátil (06:55–09:18).
- Pasa de una secuencia fija a un coordinador capaz de revisar el objetivo y replantear una tarea que cambia de tamaño o se atasca (09:18–11:19).
- Usa pruebas repetibles para comprobar comportamiento. En revisión, una compilación rota bloquea la integración y una preferencia menor de nombres puede esperar (11:19–13:17).
- Separa comprobaciones baratas de revisiones más profundas. Describe revisores de código con familias de modelos distintas y revisiones de diseño, propósito, experiencia de usuario y seguridad. El equipo examina el registro para comprobar qué pasó y ajustar el proceso (13:17–15:01).
- Introduce un papel que busca quitar código innecesario. Después de integrar los cambios, la comprobación previa a la publicación instala el proyecto desde cero y prueba sus flujos esenciales (15:01–16:18).
- Cierra con una invitación a probar el taller y con la advertencia de que el proceso seguirá evolucionando (16:18–18:26).

## Cifras del hablante

| Cifra | Qué mide | Minuto |
| --- | --- | --- |
| 1,1–1,2 veces y mediana de 4,5 veces | Clauson contrasta las mejoras iniciales con un estudio interno de equipos de Amazon Stores que cambiaron su forma de trabajar. Define la segunda medida respecto a la velocidad histórica propia de cada equipo. | 00:38–01:52 |
| Aproximadamente 10 % | Proporción de cambios que identifica como nuevas funciones. Describe también pruebas, correcciones y pequeños ajustes. | 06:19–06:55 |
| 2–3, 10–20 y más de 50 sesiones | Escalas de sesiones simultáneas que el ponente cita para distintas etapas de su equipo. | 07:20–10:38 |
| Alrededor del 20 % del tiempo | Dedicación a pruebas que Clauson declara para su equipo. | 11:56–12:13 |
| Seis revisores | Número de revisores que describe después del filtro rápido. | 13:17–14:27 |

## Límites que reconoce

- Algunos equipos fueron más lentos durante la transición. Las cifras proceden de Amazon y se comparan con líneas base internas.
- La cantidad de PR mezcla funciones nuevas, pruebas y correcciones. El ponente usa también la capacidad de gestionar sesiones a la vez.
- Las secuencias fijas se atascan en trabajos no estándar. La revisión de todos los comentarios puede introducir vueltas improductivas.
- Ultra Mode seguía en vista previa para desarrolladores en el momento de la charla. El ponente espera seguir cambiando el proceso.

## Advertencias sobre la transcripción

- «air message» se interpreta como «error message» por el ejemplo de revisión de experiencia de usuario. Las variantes de «Ultramode» se han normalizado como Ultra Mode.
- Los números son declaraciones del ponente. La grabación no aporta datos independientes para reproducir el estudio interno.

[Programa oficial de AI Engineer Code Summit 2026](https://ai.engineer/code/2026/schedule)
