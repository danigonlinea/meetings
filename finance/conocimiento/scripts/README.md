# Scripts de comprobación de la guía

Ejecuta estos scripts cuando quieras aplicar una regla a un caso. Cada script indica
qué datos necesita, qué calcula y cómo avisa si faltan datos.

| Comprobación | Script | Enseñanza |
| --- | --- | --- |
| Medir cuánto cambia el peso de un país, sector o empresa en la cartera | [exposicion.py](exposicion.py) | [Carteras y diversificación](../carteras.md#construcción) · [Ejemplo del 70 % al 85 %](../casos.md#dos-fondos-distintos-pueden-aumentar-la-misma-exposición) |

## Comparar una exposición

Desde la raíz del repositorio, ejecuta el ejercicio de exposición a EE. UU.

```bash
python3 finance/conocimiento/scripts/exposicion.py finance/conocimiento/scripts/solapamiento-ejemplo.csv
```

El resultado esperado es **70 % antes**, **85 % después** y **15 puntos porcentuales**
de aumento. Los porcentajes son los del ejercicio fechado.

Para comprobar tu caso, prepara un CSV con la misma cabecera. Incluye una fila por
posición e indica su peso antes y después y qué porcentaje de ella está expuesto al
país, sector o empresa que estás midiendo. Usa ese mismo objetivo en todas las filas
y conserva la fecha y la fuente de las cifras junto al CSV. Ambos conjuntos de pesos
deben sumar 100 %. Para una posición que entra o sale, pon `0` en el peso correspondiente.

Introduce porcentajes sin el signo `%` y usa punto decimal (o coma entre comillas).
Si la exposición se desconoce, deja la última celda vacía. Usa `0` cuando sepas que
la posición carece de exposición al objetivo. Si defines un máximo de exposición,
pásalo con `--limite`.

El código de salida es `0` si hay un cálculo, `1` si falta la exposición de una
posición con peso y `2` si la entrada es inválida.
