---
title: "Auditoría de fidelidad de los vídeos del 7 al 13 de diciembre de 2026"
date: 2026-12-14
type: revision
category: finance
tags: [auditoría, trazabilidad, transcripciones, ingesta, ai-engineer]
status: final
---

# Auditoría de fidelidad de los vídeos del 7 al 13 de diciembre de 2026

Los cuatro vídeos de la semana con resumen en el repositorio tenían sus tesis principales recogidas. Los cuatro necesitaban correcciones. Ágora tenía el mayor hueco de cobertura y Kiro omitía las condiciones concretas de integración. El contraste con la imagen identificó a Barrick Mining y dos clases de fondos, y reveló una discrepancia sobre la deuda de NVIDIA. La [síntesis](investment/reports/sintesis-videos-2026-12-07-a-13.md) recoge las conclusiones de las cuatro fuentes.

## Alcance

Semana natural anterior, del 7 al 13 de diciembre, por fecha de publicación de YouTube. Se cruzaron los metadatos de las transcripciones con YouTube. Ágora se celebró el 24 de noviembre y se publicó el 11 de diciembre. La revisión partió de `1d74ef1`, entonces igual a `origin/main`. La duración conjunta era 2:42:25. Se recorrieron los 4.642 segmentos de subtítulos automáticos de las cuatro grabaciones y se cotejaron citas, cifras, actores, matices y cambios de tema. Se examinaron fotogramas de pasajes seleccionados de los tres vídeos financieros para comprobar datos de pantalla. La revisión de Kiro se basó en la transcripción. Las transcripciones originales se conservaron.

## Hallazgos y correcciones

| Resumen | Qué se corrigió | Evidencia |
| --- | --- | --- |
| [Grandes patrimonios](finance/videos/la-pizarra-de-andres/2026-12-09-gestion-dinero-grandes-patrimonios/summary.md) | Se restituyeron los múltiplos de la cartera y su comparación, las diferencias a tres y seis meses, y los cuatro vehículos que coinciden en la minera. El 10 % en alternativos es una preferencia del gestor para las carteras grandes que comenta. Se recogieron los avales y límites de BlackRock y Jupiter y la mención al fondo de bonos de catástrofe. La suma de exposiciones es una aplicación inferida. En pantalla se identificaron Barrick Mining, los cuatro fondos subyacentes y las clases de BlackRock y Jupiter. | [01:26](https://www.youtube.com/watch?v=kbVcXgsQYG8&t=86s) · [07:34](https://www.youtube.com/watch?v=kbVcXgsQYG8&t=454s) · [11:43](https://www.youtube.com/watch?v=kbVcXgsQYG8&t=703s) · [19:04](https://www.youtube.com/watch?v=kbVcXgsQYG8&t=1144s) |
| [Ágora Barcelona](finance/videos/myinvestor/2026-12-11-agora-barcelona-indexados-etf/summary.md) | Se restituyó el tramo sobre fondo, cartera automatizada, productos apalancados y posicionamiento de Fidelity. Se añadieron el ETP de bitcoin, el Vanguard Global All Cap, los indexados regionales de Fidelity y las asignaciones de Xtrackers. Se precisó el diferimiento fiscal que describe la mesa y se anotó que el ejemplo de costes usa euros en el audio y dólares en la diapositiva. El caso puntual de tracking error y el 3–4 % que un ponente presenta como «asegurado» llevan su limitación junto a la afirmación. | [25:09](https://www.youtube.com/watch?v=Xjzly1_L2uI&t=1509s) · [54:17](https://www.youtube.com/watch?v=Xjzly1_L2uI&t=3257s) · [57:20](https://www.youtube.com/watch?v=Xjzly1_L2uI&t=3440s) · [1:11:09](https://www.youtube.com/watch?v=Xjzly1_L2uI&t=4269s) · [1:34:40](https://www.youtube.com/watch?v=Xjzly1_L2uI&t=5680s) |
| [Kiro Crew](ai/ai-engineer/2026-12-11-kiro-crew-equipo-una-persona/summary.md) | Se añadieron el voto por revisor, la condición de unanimidad, el tratamiento de los vetos y las tres cadencias de seguridad. Las sesiones son «50 o más» por desarrollador al final del recorrido. El volumen de PR y las cifras de productividad se devolvieron a su contexto de contribuciones y líneas base internas. | [01:22](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=82s) · [04:49](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=289s) · [10:32](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=632s) · [14:25–16:13](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=865s) |
| [Actualización de mercados](finance/videos/la-pizarra-de-andres/2026-12-13-actualizacion-mercados-hacia-donde/summary.md) | Se incorporaron la advertencia frente a operar con titulares, los matices de cobertura, el escenario condicional del Brent y la magnitud de los rebotes retrospectivos que cita en Wizz Air. La postura de Wizz Air quedó como seguimiento personal. El cierre recoge la preferencia del ponente por fondos para la mayoría de su audiencia. El rótulo confirma MSCI World para la comparación y el balance mostrado contradice la afirmación de que NVIDIA carece de deuda bruta. | [03:01](https://www.youtube.com/watch?v=T5ThaRcqFXE&t=181s) · [08:19](https://www.youtube.com/watch?v=T5ThaRcqFXE&t=499s) · [11:07](https://www.youtube.com/watch?v=T5ThaRcqFXE&t=667s) · [12:47](https://www.youtube.com/watch?v=T5ThaRcqFXE&t=767s) · [14:39](https://www.youtube.com/watch?v=T5ThaRcqFXE&t=879s) |

## Cobertura de publicaciones

- Los dos vídeos de formato largo del canal principal de Andrés en la semana estaban en el repositorio. El del día 9 figura en el informe de canal del día 11. La tabla de ingestas del informe semanal del día 14 registra el del día 13. El canal secundario queda fuera de las fuentes de ingesta del repositorio. [Canal principal](https://www.youtube.com/@lapizarradeandres/videos) · [Informe de canal](investment/reports/informe-canal-la-pizarra-de-andres-2026-12-11.md) · [Informe semanal](investment/reports/informe-semanal-2026-12-14.md)
- Ágora estaba en la carpeta de contenido propio de MyInvestor. Los dos clips del RSS que quedaron sin resumen se publicaron el día 14, fuera de la semana auditada. El cero de la detección semanal se refiere a webinars del catálogo del blog. [Publicaciones de MyInvestor](https://www.youtube.com/@MyInvestorEspana/videos) · [Catálogo de webinars](https://blog.myinvestor.es/escuelamyinvestor/webinars/)
- Kiro es la única ingesta de las listas NYC y Code Summit con fecha de esa semana en el catálogo recuperado. El canal de AI Engineer sí publicó más. El cruce del RSS, la pestaña de vídeos, la de directos y los metadatos por vídeo identificó 16 publicaciones adicionales sin resumen en la semana. Sus IDs no aparecen en las listas NYC y Code Summit recuperadas. Dos listas de NYC advierten de una enumeración parcial, así que la adscripción al catálogo de las piezas sin identificar queda abierta. [Vídeos de AI Engineer](https://www.youtube.com/@aiDotEngineer/videos) · [Directos](https://www.youtube.com/@aiDotEngineer/streams) · [Catálogo del repositorio](ai/ai-engineer/catalogo.md)

| Fecha de publicación | Vídeos adicionales de AI Engineer sin resumen |
| --- | --- |
| 7 de diciembre | [I deleted 90% of my harness](https://www.youtube.com/watch?v=AnUH-wLTizU) · [Agent Migrations with ast-grep](https://www.youtube.com/watch?v=BLXKd0IUqM8) · [Sydney Keynote Day 1](https://www.youtube.com/watch?v=foA3Iio0Uzs) |
| 8 de diciembre | [Build Your Own Agent Harness](https://www.youtube.com/watch?v=8ySD9XA19_Y) · [The Rise of the Agent Workforce](https://www.youtube.com/watch?v=1KedACPCONk) · [Sydney Keynote Day 2](https://www.youtube.com/watch?v=ijF-QqQzsZM) |
| 9 de diciembre | [AFK Engineering 1](https://www.youtube.com/watch?v=GURwzKssTnk) · [AFK Engineering 2](https://www.youtube.com/watch?v=8y9S9nh60zQ) · [AFK Engineering 3](https://www.youtube.com/watch?v=G1vNAkHrKIQ) |
| 10 de diciembre | [What Your AI Doesn't Know](https://www.youtube.com/watch?v=4P4T9fvAsmA) · [Building a Safe Software Factory](https://www.youtube.com/watch?v=c3Zw3I_aowU) |
| 11 de diciembre | [Forget AGI](https://www.youtube.com/watch?v=-ZQHi-OiED0) |
| 12 de diciembre | [What It Takes to Run a Company on Agent Swarms](https://www.youtube.com/watch?v=UexsaUJzmjg) · [Earning Autonomy](https://www.youtube.com/watch?v=PEkRWqhBbl4) |
| 13 de diciembre | [Agentic Code Review with Omnigent](https://www.youtube.com/watch?v=TqWEJhxcWzk) · [Keep the Harness, Own Your Inference](https://www.youtube.com/watch?v=8qaJcrhTraA) |

## Qué queda abierto

- Los subtítulos carecen de etiquetas de hablante. La atribución individual de la mesa es inferida. Las clases de la comparación de divisa y de parte del catálogo de Ágora, el cálculo exacto de la proyección de costes de Vanguard y la base de las métricas internas de Kiro tienen los límites señalados en cada resumen.
- El cribado mecánico de la skill marca encabezados de finanzas ausentes en Kiro. Kiro cumple el esquema técnico de AI Engineer. Los demás avisos del cribado se revisaron contra los segmentos, incluyendo cifras escritas con otra puntuación y patrones que capturaban minutos como cifras.
