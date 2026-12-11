#!/usr/bin/env python3
"""Consulta un fondo por ISIN o aplica una regla a datos de un activo."""

import argparse
import json
import re
import sys
from decimal import Decimal, DecimalException
from pathlib import Path

from reglas_inversion import DatosInsuficientes, REGLAS, aplicar


RAIZ = Path(__file__).resolve().parents[3]
CATALOGO = RAIZ / "investment/fondos-myinvestor/listado-app/fondos.json"


def constante_invalida(valor):
    raise ValueError(f"{valor} no es un número JSON válido.")


def leer_json(ruta):
    texto = sys.stdin.read() if ruta == "-" else Path(ruta).read_text(encoding="utf-8-sig")
    datos = json.loads(texto, parse_float=Decimal, parse_constant=constante_invalida)
    if not isinstance(datos, dict):
        raise ValueError("Se espera un objeto JSON.")
    return datos


def comprobar(nombre, datos):
    if nombre not in REGLAS:
        return {"estado": "entrada_invalida", "detalle": f"Regla desconocida: {nombre}."}
    regla = REGLAS[nombre]
    resultado = {"guia": regla.guia, "alcance": regla.alcance}
    try:
        resultado["resultado"] = aplicar(nombre, datos)
    except DatosInsuficientes as error:
        return {"estado": "datos_insuficientes", **resultado, "detalle": str(error)}
    except (ValueError, DecimalException) as error:
        return {"estado": "entrada_invalida", **resultado, "detalle": str(error)}
    return {"estado": "calculado", **resultado}


def ficha(datos):
    if not isinstance(datos.get("comprobaciones"), dict) or not datos["comprobaciones"]:
        raise ValueError("Incluye al menos una regla en el objeto comprobaciones.")
    resultado = {clave: datos[clave] for clave in ("activo", "fecha", "fuente") if clave in datos}
    resultado["comprobaciones"] = {
        nombre: comprobar(nombre, campos) for nombre, campos in datos["comprobaciones"].items()
    }
    return resultado


def localizar(catalogo, isin):
    if not re.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}[0-9]", isin):
        raise ValueError(f"ISIN con formato inválido: {isin}.")
    for fondo in catalogo["fondos"]:
        if fondo["isin"] == isin:
            return {clave: fondo.get(clave) for clave in ("isin", "nombre", "divisa", "categoria", "gestion", "ter")}
    return None


def fondo(args):
    if args.coste_cambio is not None and (args.importe is None or args.comparar is None):
        raise ValueError("--coste-cambio requiere --importe y --comparar.")
    if args.comparar == args.isin:
        raise ValueError("Para comparar, indica dos ISIN distintos.")
    catalogo = leer_json(CATALOGO)
    resultado = {"fuente": str(CATALOGO.relative_to(RAIZ)), "fecha_captura": catalogo["fuente"]["snapshot"]}
    actual = localizar(catalogo, args.isin)
    if actual is None:
        return {
            "estado": "datos_insuficientes", **resultado,
            "detalle": f"El ISIN {args.isin} no figura en esta captura.",
        }
    resultado["fondo"] = actual
    resultado["coste"] = comprobar(
        "ter", dict(ter_pct=actual["ter"], importe=args.importe, max_ter_pct=args.max_ter)
    )
    if args.comparar is None:
        return resultado
    alternativa = localizar(catalogo, args.comparar)
    if alternativa is None:
        resultado["comparacion"] = {
            "estado": "datos_insuficientes",
            "detalle": f"El ISIN {args.comparar} no figura en esta captura.",
        }
        return resultado
    resultado["alternativa"] = alternativa
    comparacion = {
        "estado": "calculado",
        "guia": REGLAS["cambio-fondo"].guia,
        "diferencias_de_catalogo": [
            clave for clave in ("divisa", "categoria", "gestion") if actual[clave] != alternativa[clave]
        ],
        "pendiente_de_contrastar": ["mandato o índice", "cobertura", "distribución", "costes vigentes"],
    }
    if actual["ter"] is None or alternativa["ter"] is None:
        comparacion.update(estado="datos_insuficientes", detalle="Falta el TER de al menos una clase.")
    else:
        comparacion["ter_actual_menos_alternativa_pp"] = Decimal(str(actual["ter"])) - Decimal(str(alternativa["ter"]))
        if args.coste_cambio is not None:
            comparacion["cambio"] = comprobar(
                "cambio-fondo",
                dict(importe=args.importe, coste_cambio=args.coste_cambio,
                     ter_actual_pct=actual["ter"], ter_alternativa_pct=alternativa["ter"]),
            )
    resultado["comparacion"] = comparacion
    return resultado


def codigo_salida(resultado):
    if resultado.get("estado") == "entrada_invalida":
        return 2
    if resultado.get("estado") == "datos_insuficientes":
        return 1
    return max(
        (codigo_salida(valor) for valor in resultado.values() if isinstance(valor, dict)),
        default=0,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    opciones = parser.add_subparsers(dest="orden", required=True)
    opciones.add_parser("reglas", help="lista las comprobaciones y sus guías")
    plantilla = opciones.add_parser("plantilla", help="genera la entrada JSON de una regla")
    plantilla.add_argument("regla", choices=REGLAS)
    regla = opciones.add_parser("regla", help="ejecuta una regla")
    regla.add_argument("regla", choices=REGLAS)
    regla.add_argument("archivo", help="objeto JSON con los campos de la regla, o - para stdin")
    activo = opciones.add_parser("activo", help="ejecuta varias reglas sobre un activo")
    activo.add_argument("archivo", help="ficha JSON con un objeto comprobaciones, o - para stdin")
    empresa = opciones.add_parser("empresa", help="consulta una acción por ticker en Yahoo Finance")
    empresa.add_argument("ticker", type=str.upper, help="símbolo de Yahoo Finance (por ejemplo, GRF.MC)")
    empresa.add_argument("--plantilla", action="store_true", help="genera la ficha de caja y deuda para completar")
    consulta = opciones.add_parser("fondo", help="consulta el TER por ISIN en la captura local")
    consulta.add_argument("isin", type=str.upper)
    consulta.add_argument("--comparar", type=str.upper, metavar="ISIN")
    consulta.add_argument("--max-ter", type=Decimal, help="umbral de TER en porcentaje")
    consulta.add_argument("--importe", type=Decimal, help="capital sobre el que estimar el coste")
    consulta.add_argument("--coste-cambio", type=Decimal, help="coste total estimado en la moneda del importe")
    args = parser.parse_args()
    try:
        if args.orden == "reglas":
            resultado = {nombre: {"titulo": r.titulo, "guia": r.guia} for nombre, r in REGLAS.items()}
        elif args.orden == "plantilla":
            resultado = REGLAS[args.regla].campos
        elif args.orden == "regla":
            resultado = comprobar(args.regla, leer_json(args.archivo))
        elif args.orden == "activo":
            resultado = ficha(leer_json(args.archivo))
        elif args.orden == "empresa":
            from empresa import consulta_empresa, plantilla_empresa

            resultado = consulta_empresa(args.ticker)
            if args.plantilla:
                resultado = plantilla_empresa(resultado)
        else:
            resultado = fondo(args)
    except DatosInsuficientes as error:
        resultado = {"estado": "datos_insuficientes", "detalle": str(error)}
    except (ValueError, OSError, DecimalException) as error:
        resultado = {"estado": "entrada_invalida", "detalle": str(error)}
    print(json.dumps(resultado, ensure_ascii=False, indent=2, default=str))
    return codigo_salida(resultado)


if __name__ == "__main__":
    raise SystemExit(main())
