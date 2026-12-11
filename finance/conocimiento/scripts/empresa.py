"""Datos de una cotizada desde Yahoo Finance para las comprobaciones de la guía."""

from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
import re
from urllib.parse import quote

from reglas_inversion import DatosInsuficientes


BALANCE = {
    "deuda_total": "TotalDebt",
    "caja_y_equivalentes": "CashAndCashEquivalents",
    "caja_e_inversiones_corto_plazo": "CashCashEquivalentsAndShortTermInvestments",
    "deuda_neta_yahoo": "NetDebt",
    "patrimonio_atribuible": "StockholdersEquity",
    "patrimonio_con_minoritarios": "TotalEquityGrossMinorityInterest",
}
RESULTADOS = {
    "ingresos_totales": "TotalRevenue",
    "ingresos_operativos": "OperatingRevenue",
    "resultado_operativo": "OperatingIncome",
    "beneficio_neto": "NetIncome",
    "ebitda": "EBITDA",
    "ebitda_normalizado_yahoo": "NormalizedEBITDA",
    "bpa_diluido": "DilutedEPS",
}
FLUJOS = {
    "flujo_operativo": "OperatingCashFlow",
    "capex_con_signo_yahoo": "CapitalExpenditure",
    "flujo_caja_libre_yahoo": "FreeCashFlow",
    "depreciacion_y_amortizacion": "DepreciationAndAmortization",
}
RATIOS_YAHOO = {
    "p_b": "priceToBook",
    "valor_libros_por_accion": "bookValue",
    "per": "trailingPE",
    "ev_ebitda": "enterpriseToEbitda",
    "ebitda_ultimos_12_meses": "ebitda",
}


def decimal_o_nulo(valor):
    try:
        numero = Decimal(str(valor))
    except InvalidOperation:
        return None
    return numero if numero.is_finite() else None


def fecha_utc(epoch):
    segundos = decimal_o_nulo(epoch)
    if segundos is None or segundos <= 0:
        return None
    try:
        return datetime.fromtimestamp(float(segundos), timezone.utc).isoformat(timespec="seconds")
    except (OverflowError, OSError, ValueError):
        return None


def estado_financiero(tabla, campos, moneda, frecuencia):
    if tabla is None or tabla.empty:
        return None
    for fecha in sorted(tabla.columns.unique(), reverse=True):
        columna = tabla[fecha]
        if columna.ndim != 1:
            continue
        valores = {nombre: decimal_o_nulo(columna.get(campo)) for nombre, campo in campos.items()}
        if any(valor is not None for valor in valores.values()):
            return {
                "periodo_yahoo": fecha.date().isoformat(),
                "frecuencia": frecuencia,
                "moneda": moneda,
                "unidad": "importe en moneda declarada sin escala, con BPA por acción",
                **valores,
            }
    return None


def calculos_de_balance(balance):
    if balance is None:
        return
    deuda, caja = balance["deuda_total"], balance["caja_y_equivalentes"]
    balance["deuda_menos_caja_y_equivalentes"] = deuda - caja if deuda is not None and caja is not None else None


def consulta_empresa(simbolo, crear_ticker=None):
    if not re.fullmatch(r"[A-Z0-9][A-Z0-9.=-]{0,24}", simbolo):
        raise ValueError(f"Ticker inválido: {simbolo}. Usa el símbolo exacto de Yahoo Finance.")
    if crear_ticker is None:
        try:
            from yfinance import Ticker
        except ModuleNotFoundError as error:
            raise ValueError("Instala la dependencia opcional con: python3 -m pip install yfinance==1.8.0") from error
        crear_ticker = Ticker

    activo = crear_ticker(simbolo)
    incidencias = []

    def obtener(nombre, operacion, **opciones):
        try:
            return operacion(**opciones)
        except Exception as error:
            # Una fuente parcial puede seguir siendo útil si la otra consulta falla.
            incidencias.append(f"{nombre}: {type(error).__name__}.")
            return None

    info = obtener("Datos de cotización", activo.get_info) or {}
    simbolo_yahoo = info.get("symbol")
    if simbolo_yahoo and simbolo_yahoo.upper() != simbolo:
        raise ValueError(f"Yahoo devolvió {simbolo_yahoo} al pedir {simbolo}. Comprueba la clase.")
    tipo = info.get("quoteType")
    if tipo and tipo != "EQUITY":
        raise ValueError(f"Yahoo Finance clasifica {simbolo} como {tipo}. Usa el ticker de una acción.")
    moneda = info.get("financialCurrency")
    anual = estado_financiero(
        obtener("Balance anual", activo.get_balance_sheet, freq="yearly"), BALANCE, moneda, "anual",
    )
    trimestral = estado_financiero(
        obtener("Balance trimestral", activo.get_balance_sheet, freq="quarterly"), BALANCE, moneda, "trimestral",
    )
    ingresos = estado_financiero(
        obtener("Resultados anuales", activo.get_income_stmt, freq="yearly"), RESULTADOS, moneda, "anual",
    )
    flujos = estado_financiero(
        obtener("Flujos anuales", activo.get_cash_flow, freq="yearly"), FLUJOS, moneda, "anual",
    )
    precio = decimal_o_nulo(info.get("regularMarketPrice"))
    ratios = {nombre: decimal_o_nulo(info.get(clave)) for nombre, clave in RATIOS_YAHOO.items()}
    if not any((precio is not None, anual, trimestral, ingresos, flujos, any(v is not None for v in ratios.values()))):
        raise DatosInsuficientes("Yahoo Finance no devolvió datos. Revisa el ticker o vuelve a consultar más tarde.")

    reciente = anual
    if trimestral and (anual is None or trimestral["periodo_yahoo"] > anual["periodo_yahoo"]):
        reciente = trimestral
    calculos_de_balance(anual)
    if reciente is not anual:
        calculos_de_balance(reciente)

    ebitda_aproximado = None
    if ingresos and flujos and ingresos["periodo_yahoo"] == flujos["periodo_yahoo"] and moneda:
        operativo = ingresos["resultado_operativo"]
        amortizacion = flujos["depreciacion_y_amortizacion"]
        if operativo is not None and amortizacion is not None:
            ebitda_aproximado = operativo + amortizacion

    return {
        "estado": "consultado",
        "fuente": f"https://finance.yahoo.com/quote/{quote(simbolo, safe='')}/",
        "consultado_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "ticker": info.get("symbol") or simbolo,
        "nombre": info.get("longName") or info.get("shortName"),
        "mercado": info.get("fullExchangeName") or info.get("exchange"),
        "sector": info.get("sector"),
        "cotizacion": {
            "precio_sesion_regular": precio,
            "fecha_utc": fecha_utc(info.get("regularMarketTime")),
            "moneda": info.get("currency"),
            "estado_mercado": info.get("marketState"),
            "capitalizacion_yahoo": decimal_o_nulo(info.get("marketCap")),
        },
        "ratios_yahoo": ratios,
        "balance_reciente": reciente,
        "balance_anual": anual,
        "resultados_anuales": ingresos,
        "flujos_anuales": flujos,
        "ebitda_anual_aproximado": {
            "importe": ebitda_aproximado,
            "metodo": "Resultado operativo más depreciación y amortización de flujos del mismo ejercicio.",
            "periodo_yahoo": ingresos["periodo_yahoo"] if ebitda_aproximado is not None else None,
            "moneda": moneda,
        },
        "incidencias": incidencias,
    }


def plantilla_empresa(datos):
    balance = datos["balance_reciente"] or {}
    deuda = balance.get("deuda_total")
    if deuda is not None:
        deuda = int(deuda) if deuda == deuda.to_integral_value() else float(deuda)
    return {
        "activo": datos["ticker"],
        "fecha": balance.get("periodo_yahoo"),
        "fuente": datos["fuente"],
        "comprobaciones": {
            "caja-deuda": {
                "deuda_financiera": deuda,
                "caja_disponible": None,
                "ebitda_normalizado": None,
                "caja_operativa_neta_prevista": None,
                "vencimientos_previstos": None,
            },
        },
    }
