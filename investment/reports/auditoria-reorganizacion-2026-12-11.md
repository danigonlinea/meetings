---
title: "Revisión adversarial de la reorganización del repositorio"
date: 2026-12-11
type: revision
category: finance
tags: [auditoría, trazabilidad, ingesta, documentación]
status: final
---

# Revisión adversarial de la reorganización del repositorio

Se revisó el cambio `962e6e8…6bbe4c3` por dos vías. Una comprobó el encargo de
separar la base de conocimiento, las fuentes y la inversión aplicada. La otra
contrastó las rutas y las instrucciones con los archivos y los comandos del repositorio.

| Hallazgo | Corrección |
| --- | --- |
| La guía presentaba la horquilla como exclusiva de los ETF. El vídeo de Andrés aplica el criterio también a acciones. | Una página reúne [horquilla, liquidez visible y tipos de orden](../../finance/conocimiento/negociacion-en-bolsa.md). El capítulo de [ETF](../../finance/conocimiento/etf.md) recoge la liquidez de sus activos. El de [fondos](../../finance/conocimiento/fondos.md) reúne coste, divisa, valor liquidativo y salida. |
| Parte de las enseñanzas enlazaba al minuto del vídeo sin indicar el resumen local. Un ejemplo atribuía de forma directa una intervención sin etiquetas de voz. | Las páginas temáticas enlazan los resúmenes y los pasajes. El [ejercicio de solapamiento](../../finance/conocimiento/casos.md#dos-fondos-distintos-pueden-aumentar-la-misma-exposición) conserva los supuestos de la mesa y el formato ETF del ejemplo. |
| La auditoría del 3 de diciembre citaba documentos que habían cambiado, y varios textos del laboratorio presentaban una propuesta retirada como operativa. | Se fijaron las citas de la [auditoría histórica](auditoria-myinvestor-propuestas-2026-12-03.md) a la revisión que contiene sus cifras y se aclaró qué propuesta corresponde a la decisión vigente. Se repararon enlaces a líneas y referencias a anexos retirados. |
| El catálogo contaba 2.008 fichas el 11 de diciembre y la documentación indicaba 2.007. El comando atribuía al MCP las 28 fichas fuera del listado y regenerar el índice MCP incorporaba también fichas de la app. | La [documentación del catálogo](../fondos-myinvestor/README.md) distingue el listado de la app del volcado MCP detenido. El índice histórico solo incluye los ISIN registrados en ese volcado y se puede regenerar sin acceso al MCP. |
| Las instrucciones de ingesta podían dejar la guía desactualizada al rectificar un resumen. Otras copiaban un recuento antiguo de AI Engineer o remitían siempre al glosario financiero. | Las skills enlazan el paso de actualización del seguimiento y la guía. `verify.py` exige una fila por resumen financiero y detecta enlaces inválidos y duplicados. La documentación remite al catálogo de AI Engineer y a los glosarios de cada categoría. |

El seguimiento tenía 101 resúmenes financieros y una fila por resumen. La
comprobación general cubre 103 resúmenes de finanzas e IA. Dos están registrados
como transcripciones pegadas. El contraste con subtítulos se hizo sobre los
pasajes afectados por los hallazgos de la guía.
