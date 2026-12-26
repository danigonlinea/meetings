---
title: "Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley"
date: 2026-11-29
type: meeting-summary
category: ai
tags: [ai-engineer, code-summit, ontologias, guardarrailes, neurosimbolico, knowledge-graph, hooks, shacl]
status: final
source: "https://www.youtube.com/watch?v=438fSpJ-FjE"
---

# Ontologies as Guardrails for Agents

- Frank Coyle se presenta como profesor en UC Berkeley y figura en el título.
- Publicación del 29/11/2026 en AI Engineer (AIE CODE Summit 2026). Duración: 26:36.
- Transcripción: `invest-ai-engineer-ontologias-como-guardarrailes.txt` (subtítulos automáticos en inglés).
- Temas: IA neurosimbólica, bucle del agente como flujo de datos, hooks, ontologías, grafos de conocimiento, validación.

> Subtítulos automáticos en inglés sin etiquetas de hablante. Hay una sola voz. Se conservan las marcas de tiempo y los errores de reconocimiento.

## Resumen ejecutivo

- Coyle sitúa dos linajes: la IA agéntica y las ontologías, y propone unirlos en IA neurosimbólica: razonamiento probabilístico dentro y restricciones lógicas fuera.
- Explica que un LLM no almacena hechos: trabaja en un espacio latente y las alucinaciones forman parte de su naturaleza probabilística.
- Describe el bucle del agente como un flujo de datos con puntos donde insertar guardarraíles: antes y después de cada llamada a herramienta, y también mediante los eventos hook de Claude Code.
- Presenta el camino en cuatro escalones: taxonomía, ontología, grafo de conocimiento y guardarraíles; recomienda reutilizar vocabularios existentes (schema.org, FOAF, SKOS, PROV-O).
- Muestra cómo RDFS y OWL permiten inferir hechos (dominio y rango, propiedades transitivas, inversas y funcionales) y cómo las relaciones pueden llevar sus propios metadatos de procedencia.
- Enumera las herramientas de validación: Pydantic para formato, SHACL para la forma del grafo, SPARQL para consultas y SWRL para reglas.

## Tesis de la charla

Coyle sostiene que un agente puede producir una llamada a herramienta válida y aun así violar las reglas del dominio; para evitarlo propone poner definiciones compartidas y restricciones lógicas alrededor del LLM, en los puntos del bucle donde se puede comprobar (02:30–03:30, 09:00–11:30).

## Técnicas y decisiones

- Abre con una analogía con la feria de ordenadores de 1983 en San Francisco y la aparición de los chips 8080 y 6502, para comparar el momento actual con el de entonces (00:30–01:30).
- Define IA neurosimbólica y cita a Gruber para ontología: «especificación formal de una conceptualización compartida» (02:30–03:00).
- Recuerda el teorema de Böhm-Jacopini (secuencia, condicional y bucle bastan para computar) para explicar por qué un LLM con bucles preocupa (05:45–06:45).
- Dibuja el bucle: el código convierte la petición en tokens, inyecta la lista de herramientas, recibe una llamada, la ejecuta y devuelve el resultado al modelo; cada paso es un punto de control (07:15–09:45).
- Describe la parada del modelo por motivo (stop reason) y propone validar la forma de la entrada a la herramienta y la semántica del resultado (10:00–11:20).
- Enumera los eventos hook de Claude Code: inicio y fin de sesión, envío de prompt, petición de permiso, pre-tool use y post-tool use (11:30–13:00).
- Propone el camino de construcción: glosario y taxonomía, ontología con clases y atributos, grafo de conocimiento con hechos y finalmente guardarraíles y reglas; empezar reutilizando términos de FOAF, schema.org, SKOS y PROV-O (15:15–18:30).
- Presenta OntoExplorer, una herramienta en su web para encontrar ontologías relevantes a partir de una descripción del dominio (18:30–20:15).
- Explica inferencia con RDFS (dominio y rango), propiedades transitivas, inversas, funcionales y owl:sameAs con OWL, y cómo una relación puede ser una entidad con procedencia (20:45–23:45).
- Nombra las herramientas de control: Pydantic (errores de validación), SHACL (forma del JSON), SPARQL (consultas), SWRL (reglas), ODRL (políticas) y PROV-O (procedencia) (24:00–25:45).

## Cifras del hablante

| Cifra | Qué mide | Minuto |
| --- | --- | --- |
| 1983 | Año de la West Coast Computer Fair que usa como analogía | 00:30 |
| 4.096 números | Dimensión de los embeddings que menciona para el espacio latente | 04:15–04:30 |

## Límites que reconoce

- Los sistemas expertos de los años ochenta no escalaron; Coyle dice que ahora no se escala la experiencia sino que se extraen las reglas de la propia organización (16:45–17:15).
- Las ontologías exigen acordar definiciones y términos; pone el ejemplo del perrito caliente como sándwich o no (14:00–15:15).
- Los hooks de Claude cambian con el tiempo y hay que estar atento a su forma actual (11:45–12:00).
- La charla no muestra una evaluación con cifras de un agente con y sin guardarraíles; describe mecanismos y herramientas (todo el tramo 11:00–25:45).
- Cierra admitiendo que se queda sin tiempo para política y gobernanza y remite a ODRL y PROV-O (25:30–25:50).

## Advertencias sobre la transcripción

- «Shackle», «Sparkle» y «Swirl» (24:00–25:20) corresponden con alta probabilidad a SHACL, SPARQL y SWRL; se ha normalizado en el cuerpo y se conserva aquí la forma transcrita.
- «SCOs» (18:00–18:30) se interpreta como SKOS; «PROV-O» se cita como «provenance» y «Prov» en el audio.
- «TO Explorer» / «Anto Explorer» (18:30, 26:05) es OntoExplorer, el nombre que da en la diapositiva según el contexto.
- «Code Supreme AI» (18:30) es el sitio que cita; se conserva tal cual.

[Programa oficial de AI Engineer Code Summit 2026](https://ai.engineer/code/2026/schedule)
