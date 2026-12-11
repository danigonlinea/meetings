#!/usr/bin/env python3
"""Compara la exposición a un mismo país, sector o empresa antes y después."""

import argparse
import csv
import re
import sys
from decimal import Decimal
from pathlib import Path


COLUMNAS = ["posicion", "peso_antes", "peso_despues", "exposicion"]
CIEN = Decimal(100)


def porcentaje(texto: str) -> Decimal:
    if not re.fullmatch(r"[0-9]{1,3}(?:[.,][0-9]{1,8})?", texto):
        raise ValueError(f"{texto!r}: usa un porcentaje entre 0 y 100")
    valor = Decimal(texto.replace(",", "."))
    if valor > CIEN:
        raise ValueError(f"{texto!r}: usa un porcentaje entre 0 y 100")
    return valor


def mostrar(valor: Decimal) -> str:
    return format(valor.normalize(), "f").replace(".", ",")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="tabla con los pesos y las exposiciones")
    parser.add_argument("--limite", help="máximo de exposición después del cambio, en porcentaje")
    args = parser.parse_args()

    pesos_antes = pesos_despues = Decimal(0)
    total_antes = total_despues = Decimal(0)
    posiciones = set()
    faltan = []
    try:
        limite = porcentaje(args.limite) if args.limite is not None else None
        with args.csv.open(encoding="utf-8-sig", newline="") as archivo:
            filas = csv.DictReader(archivo, strict=True)
            if filas.fieldnames != COLUMNAS:
                raise ValueError(f"la cabecera debe ser {','.join(COLUMNAS)}")
            for fila in filas:
                try:
                    if None in fila or any(celda is None for celda in fila.values()):
                        raise ValueError("se esperan cuatro columnas")
                    posicion = fila["posicion"].strip()
                    if not posicion or posicion in posiciones:
                        raise ValueError("la posición debe tener nombre y aparecer una sola vez")
                    antes = porcentaje(fila["peso_antes"].strip())
                    despues = porcentaje(fila["peso_despues"].strip())
                    dato = fila["exposicion"].strip()
                    exposicion = porcentaje(dato) if dato else None
                except ValueError as error:
                    raise ValueError(f"línea {filas.line_num}: {error}") from error

                posiciones.add(posicion)
                pesos_antes += antes
                pesos_despues += despues
                if exposicion is not None:
                    total_antes += antes * exposicion / CIEN
                    total_despues += despues * exposicion / CIEN
                elif antes or despues:
                    faltan.append(posicion)

        if pesos_antes != CIEN or pesos_despues != CIEN:
            raise ValueError(
                f"los pesos deben sumar 100 % antes y después "
                f"(suman {mostrar(pesos_antes)} % y {mostrar(pesos_despues)} %)"
            )
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f"Entrada inválida: {error}", file=sys.stderr)
        return 2

    if faltan:
        print(f"Datos insuficientes. Falta la exposición de {', '.join(faltan)}.", file=sys.stderr)
        return 1

    print(f"Antes: {mostrar(total_antes)} %")
    print(f"Después: {mostrar(total_despues)} %")
    print(f"Cambio: {mostrar(total_despues - total_antes)} puntos porcentuales")
    if limite is not None:
        resultado = "superado" if total_despues > limite else "respetado"
        print(f"Límite de {mostrar(limite)} %: {resultado}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
