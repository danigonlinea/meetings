"""Cálculos reproducibles de la guía del inversor."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from math import prod
from statistics import stdev
from typing import Callable


CIEN = Decimal(100)


class DatosInsuficientes(ValueError):
    """Faltan datos que podrían cambiar el resultado."""


def numero(datos, campo, minimo=None, maximo=None):
    valor = datos.get(campo)
    if valor is None:
        raise DatosInsuficientes(f"Falta {campo}.")
    if type(valor) not in (int, float, Decimal):
        raise ValueError(f"{campo} debe ser un número.")
    valor = Decimal(str(valor))
    if not valor.is_finite() or (minimo is not None and valor < minimo) or (
        maximo is not None and valor > maximo
    ):
        raise ValueError(f"{campo} está fuera de rango.")
    return valor


def positivo(datos, campo):
    valor = numero(datos, campo, 0)
    if not valor:
        raise ValueError(f"{campo} debe ser mayor que cero.")
    return valor


def lista(datos, campo):
    valores = datos.get(campo)
    if valores is None or valores == []:
        raise DatosInsuficientes(f"Falta {campo}.")
    if not isinstance(valores, list) or not all(isinstance(valor, dict) for valor in valores):
        raise ValueError(f"{campo} debe ser una lista de objetos.")
    return valores


def comprobar_limite(datos, resultado, valor, campo):
    if datos.get(campo) is not None:
        limite = numero(datos, campo, 0)
        resultado[campo] = limite
        resultado["limite_superado"] = valor > limite
    return resultado


def coste_fondo(datos):
    ter = numero(datos, "ter_pct", 0)
    resultado = {"ter_pct": ter}
    if datos.get("importe") is not None:
        resultado["coste_anual_estimado"] = ter / CIEN * numero(datos, "importe", 0)
    return comprobar_limite(datos, resultado, ter, "max_ter_pct")


def cambio_fondo(datos):
    importe = positivo(datos, "importe")
    diferencia = numero(datos, "ter_actual_pct", 0) - numero(datos, "ter_alternativa_pct", 0)
    coste = numero(datos, "coste_cambio", 0)
    ahorro = importe * diferencia / CIEN
    return {
        "ahorro_anual_estimado": ahorro,
        "coste_cambio": coste,
        "equilibrio_anios": coste / ahorro if ahorro > 0 else None,
        "hay_ahorro_anual": ahorro > 0,
    }


def concentracion(datos):
    posiciones = lista(datos, "posiciones")
    n = numero(datos, "n", 1, len(posiciones))
    if n != int(n):
        raise ValueError("n debe ser entero.")
    pesos = [numero(posicion, "peso_pct", 0, 100) for posicion in posiciones]
    total = sum(pesos)
    if total > CIEN:
        raise ValueError("La suma de pesos supera 100 %. Usa pesos sobre el mismo patrimonio.")
    if total != CIEN:
        raise DatosInsuficientes(
            "Los pesos facilitados no cubren el 100 %. Incluye toda la cartera para identificar el top."
        )
    concentracion_pct = sum(sorted(pesos, reverse=True)[:int(n)])
    return comprobar_limite(datos, {
        "concentracion_pct": concentracion_pct,
        "posiciones_en_top": int(n),
    }, concentracion_pct, "max_concentracion_pct")


def series_pareadas(periodos, campos=("activo_pct", "referencia_pct")):
    fechas = []
    activos = []
    indices = []
    for periodo in periodos:
        fecha = periodo.get("fecha")
        if fecha is None:
            raise DatosInsuficientes("Falta fecha en un periodo.")
        if not isinstance(fecha, str) or date.fromisoformat(fecha).isoformat() != fecha:
            raise ValueError("Usa fechas YYYY-MM-DD en los periodos.")
        fechas.append(fecha)
        activos.append(numero(periodo, campos[0], -100))
        indices.append(numero(periodo, campos[1], -100))
    if fechas != sorted(set(fechas)):
        raise ValueError("Ordena los periodos cronológicamente y sin duplicados.")
    return fechas, activos, indices


def retorno_acumulado(retornos):
    return (prod(1 + cambio / CIEN for cambio in retornos) - 1) * CIEN


def replica(datos):
    periodos = lista(datos, "periodos")
    if len(periodos) < 2:
        raise DatosInsuficientes("Se necesitan al menos dos retornos pareados.")
    fechas, activos, indices = series_pareadas(periodos, ("fondo_pct", "indice_pct"))
    retorno_fondo = retorno_acumulado(activos)
    retorno_indice = retorno_acumulado(indices)
    dispersion = stdev(a - i for a, i in zip(activos, indices))
    resultado = {
        "periodos": len(fechas),
        "primer_cierre": fechas[0],
        "ultimo_cierre": fechas[-1],
        "fondo_acumulado_pct": retorno_fondo,
        "indice_acumulado_pct": retorno_indice,
        "diferencia_acumulada_pp": retorno_fondo - retorno_indice,
        "dispersion_muestral_por_periodo_pp": dispersion,
    }
    if datos.get("periodos_por_anio") is not None:
        frecuencia = positivo(datos, "periodos_por_anio")
        resultado["tracking_error_anualizado_pp"] = dispersion * frecuencia.sqrt()
    return resultado


def caida_maxima(retornos):
    patrimonio = maximo = Decimal(1)
    caida = Decimal(0)
    for retorno_pct in retornos:
        patrimonio *= 1 + retorno_pct / CIEN
        maximo = max(maximo, patrimonio)
        caida = min(caida, patrimonio / maximo - 1)
    return caida * CIEN


def resultados(datos):
    periodos = lista(datos, "periodos")
    fechas, activo, referencia = series_pareadas(periodos)
    acumulado_activo = retorno_acumulado(activo)
    acumulado_ref = retorno_acumulado(referencia)
    return {
        "periodos": len(fechas),
        "primer_cierre": fechas[0],
        "ultimo_cierre": fechas[-1],
        "activo_acumulado_pct": acumulado_activo,
        "referencia_acumulada_pct": acumulado_ref,
        "exceso_acumulado_pp": acumulado_activo - acumulado_ref,
        "caida_maxima_activo_pct": caida_maxima(activo),
        "caida_maxima_referencia_pct": caida_maxima(referencia),
    }


def caja_y_deuda(datos):
    deuda = numero(datos, "deuda_financiera", 0)
    caja = numero(datos, "caja_disponible", 0)
    deuda_neta = deuda - caja
    ebitda = numero(datos, "ebitda_normalizado")
    cobros = numero(datos, "caja_operativa_neta_prevista")
    vencimientos = numero(datos, "vencimientos_previstos", 0)
    return {
        "deuda_neta": deuda_neta,
        "deuda_neta_sobre_ebitda": deuda_neta / ebitda if ebitda > 0 else None,
        "saldo_antes_de_refinanciacion": caja + cobros - vencimientos,
    }


def duracion(datos):
    duracion_tipos = numero(datos, "duracion_tipos", 0)
    tipos_pb = numero(datos, "tipos_pb")
    diferencial_pb = numero(datos, "diferencial_pb")
    duracion_credito = numero(datos, "duracion_credito", 0) if diferencial_pb else Decimal(0)
    tipos_pct = -duracion_tipos * tipos_pb / CIEN
    credito_pct = -duracion_credito * diferencial_pb / CIEN
    return {
        "efecto_tipos_pct": tipos_pct,
        "efecto_diferencial_pct": credito_pct,
        "variacion_precio_pct": tipos_pct + credito_pct,
    }


def valor_accion(datos):
    precio = positivo(datos, "precio")
    resultado = {}
    for escenario in ("adverso", "central", "favorable"):
        bpa = positivo(datos, f"bpa_{escenario}")
        per = positivo(datos, f"per_{escenario}")
        valor = bpa * per
        resultado[escenario] = {"valor_por_accion": valor, "recorrido_pct": (valor / precio - 1) * CIEN}
    adv, central, fav = (resultado[e]["valor_por_accion"] for e in resultado)
    if not adv <= central <= fav:
        raise ValueError("Los valores deben quedar ordenados de adverso a favorable.")
    resultado["descuento_sobre_valor_central_pct"] = (1 - precio / central) * CIEN
    return resultado


def retorno(datos):
    desembolso = positivo(datos, "desembolso")
    valor_final = numero(datos, "valor_salida", 0) + numero(datos, "cobros", 0)
    valor_final -= numero(datos, "costes_e_impuestos", 0)
    resultado = {
        "valor_final_neto": valor_final,
        "ganancia_neta": valor_final - desembolso,
        "retorno_neto_pct": (valor_final / desembolso - 1) * CIEN,
    }
    if datos.get("alternativa_pct") is not None:
        resultado["exceso_sobre_alternativa_pp"] = resultado["retorno_neto_pct"] - numero(
            datos, "alternativa_pct"
        )
    return resultado


def orden(datos):
    lado = datos.get("lado")
    if lado is None:
        raise DatosInsuficientes("Falta lado (compra o venta).")
    if lado not in ("compra", "venta"):
        raise ValueError("lado debe ser compra o venta.")
    compra = lado == "compra"
    comprador = positivo(datos, "mejor_comprador")
    vendedor = positivo(datos, "mejor_vendedor")
    if vendedor < comprador:
        raise ValueError("El libro está cruzado.")
    titulos = positivo(datos, "cantidad")
    limite = positivo(datos, "precio_limite") if datos.get("precio_limite") is not None else None
    coste = numero(datos, "costes", 0)
    niveles = sorted(
        ((positivo(nivel, "precio"), positivo(nivel, "cantidad")) for nivel in lista(datos, "niveles")),
        reverse=not compra,
    )
    if niveles[0][0] != (vendedor if compra else comprador):
        raise ValueError("El mejor precio de los niveles debe coincidir con la punta de su lado.")
    restante, bruto = titulos, Decimal(0)
    for precio, cantidad in niveles:
        if limite is not None and (precio > limite if compra else precio < limite):
            break
        ejecutable = min(restante, cantidad)
        bruto += ejecutable * precio
        restante -= ejecutable
        if not restante:
            break
    ejecutado = titulos - restante
    neto = bruto + coste if compra else bruto - coste
    return {
        "horquilla_pct": (vendedor - comprador) / ((comprador + vendedor) / 2) * CIEN,
        "cantidad_visible_ejecutable": ejecutado,
        "cantidad_pendiente": restante,
        "precio_medio_visible": bruto / ejecutado if ejecutado else None,
        "importe_neto_estimado": neto if ejecutado else None,
    }


def alquiler(datos):
    valor = positivo(datos, "coste_total_compra")
    capital = positivo(datos, "capital_propio")
    if capital > valor:
        raise ValueError("El capital propio supera el coste total de compra.")
    neto_operativo = numero(datos, "alquiler_anual_cobrado", 0) - numero(datos, "gastos_anuales", 0)
    cuota = numero(datos, "cuota_anual", 0)
    principal = numero(datos, "principal_amortizado_anual", 0, cuota)
    caja = neto_operativo - cuota
    return {
        "renta_operativa_anual": neto_operativo,
        "rentabilidad_operativa_pct": neto_operativo / valor * CIEN,
        "caja_anual_antes_de_impuestos": caja,
        "retorno_en_caja_sobre_capital_pct": caja / capital * CIEN,
        "principal_amortizado_anual": principal,
        "retorno_sobre_capital_con_amortizacion_pct": (caja + principal) / capital * CIEN,
    }


def pignoracion(datos):
    garantia = positivo(datos, "garantia_elegible")
    prestamo = numero(datos, "deuda", 0)
    caida = numero(datos, "caida_garantia_pct", 0, 100)
    limite = positivo(datos, "ltv_max_pct")
    if limite > CIEN:
        raise ValueError("ltv_max_pct debe estar entre 0 y 100.")
    estres = garantia * (1 - caida / CIEN)
    return {
        "ltv_actual_pct": prestamo / garantia * CIEN,
        "garantia_tras_caida": estres,
        "ltv_tras_caida_pct": prestamo / estres * CIEN if estres else None,
        "limite_superado_tras_caida": prestamo > estres * limite / CIEN,
        "amortizacion_para_cumplir": max(Decimal(0), prestamo - estres * limite / CIEN),
        "garantia_adicional_para_cumplir": max(Decimal(0), prestamo / (limite / CIEN) - estres),
    }


def call(datos):
    strike = positivo(datos, "strike")
    prima = numero(datos, "prima_por_unidad", 0)
    multiplicador = positivo(datos, "multiplicador")
    cierre = numero(datos, "subyacente_al_vencimiento", 0)
    return {
        "equilibrio_al_vencimiento": strike + prima,
        "prima_total": prima * multiplicador,
        "perdida_maxima_antes_de_costes": prima * multiplicador,
        "resultado_al_vencimiento_antes_de_costes": (max(Decimal(0), cierre - strike) - prima) * multiplicador,
    }


@dataclass(frozen=True)
class Regla:
    titulo: str
    guia: str
    campos: dict
    operar: Callable
    alcance: str
    opcionales: str = ""


REGLAS = {
    "ter": Regla(
        "Coste anual estimado del TER", "../fondos.md#clase-costes-y-condiciones-de-salida",
        dict(ter_pct=None, importe=None, max_ter_pct=None), coste_fondo,
        "A patrimonio constante. Usa el TER publicado para la clase exacta.",
        "importe max_ter_pct",
    ),
    "cambio-fondo": Regla(
        "Ahorro y plazo de equilibrio al cambiar de fondo", "../fondos.md#clase-costes-y-condiciones-de-salida",
        dict(importe=None, ter_actual_pct=None, ter_alternativa_pct=None, coste_cambio=None), cambio_fondo,
        "Estimación lineal a patrimonio constante. Incluye en coste_cambio los gastos e impuestos aplicables.",
    ),
    "concentracion": Regla(
        "Peso de las mayores exposiciones", "../carteras.md#construcción",
        dict(n=None, posiciones=[{"peso_pct": None}], max_concentracion_pct=None), concentracion,
        "Para una cartera larga y completamente desglosada. Consolida cada emisor o exposición antes de introducirla.",
        "max_concentracion_pct",
    ),
    "replica": Regla(
        "Diferencia acumulada y dispersión frente al índice", "../fondos.md#fondos-indexados-y-etf-que-replican-índices",
        dict(periodos=[{"fecha": None, "fondo_pct": None, "indice_pct": None}], periodos_por_anio=None), replica,
        "Usa retornos totales pareados, en la misma moneda y con igual frecuencia. Indica periodos_por_anio para anualizar.",
        "periodos_por_anio",
    ),
    "resultados": Regla(
        "Retorno y caída máxima del activo frente a su referencia", "../gestores.md#referencia-rentabilidad-y-atribución",
        dict(periodos=[{"fecha": None, "activo_pct": None, "referencia_pct": None}]), resultados,
        "Usa retornos totales pareados, netos de aportaciones y en la misma moneda. La caída se mide al cierre de cada periodo.",
    ),
    "caja-deuda": Regla(
        "Deuda neta, apalancamiento y saldo ante vencimientos", "../acciones.md#caja-sostenible-y-solvencia",
        dict(deuda_financiera=None, caja_disponible=None, ebitda_normalizado=None,
             caja_operativa_neta_prevista=None, vencimientos_previstos=None), caja_y_deuda,
        "Usa caja accesible y un solo horizonte. La caja prevista debe incluir inversión, intereses e impuestos aplicables.",
    ),
    "duracion": Regla(
        "Sensibilidad aproximada de un bono o fondo de deuda", "../renta-fija.md#comparar-carry-crédito-duración-y-protección",
        dict(duracion_tipos=None, tipos_pb=None, diferencial_pb=None, duracion_credito=None), duracion,
        "Aproximación lineal de precio. Cupón, impago, convexidad y divisa quedan fuera del cálculo.",
        "duracion_credito",
    ),
    "valor-accion": Regla(
        "Valor por acción bajo tres escenarios de BPA y PER", "../acciones.md#precio-y-escenarios",
        dict(precio=None, bpa_adverso=None, per_adverso=None, bpa_central=None, per_central=None,
             bpa_favorable=None, per_favorable=None), valor_accion,
        "Usa BPA sostenible positivo y múltiplos de tu tesis. Precio y BPA deben estar en la misma moneda.",
    ),
    "retorno": Regla(
        "Retorno neto de un escenario", "../guia-aprendizaje-inversor.md#ficha-de-decisión",
        dict(desembolso=None, valor_salida=None, cobros=None, costes_e_impuestos=None, alternativa_pct=None), retorno,
        "Retorno total sin anualizar. Usa la misma moneda y horizonte para todos los importes y la alternativa.",
        "alternativa_pct",
    ),
    "orden": Regla(
        "Horquilla y ejecución sobre el libro visible", "../negociacion-en-bolsa.md#precio-tamaño-y-límite",
        dict(lado=None, cantidad=None, mejor_comprador=None, mejor_vendedor=None,
             niveles=[{"precio": None, "cantidad": None}], costes=None, precio_limite=None), orden,
        "Facilita el lado vendedor al comprar y el comprador al vender. Introduce los costes de la parte ejecutable.",
        "precio_limite",
    ),
    "alquiler": Regla(
        "Flujo de un alquiler y retorno sobre capital", "../otros-activos.md#comprobar-el-retorno-en-vivienda-materias-primas-y-capital-privado",
        dict(coste_total_compra=None, capital_propio=None, alquiler_anual_cobrado=None, gastos_anuales=None,
             cuota_anual=None, principal_amortizado_anual=None), alquiler,
        "Modelo anual antes de impuestos y revalorización. La cuota incluye los pagos de principal.",
    ),
    "pignoracion": Regla(
        "Pignoración bajo una caída de la garantía", "../otros-activos.md#alternativos-opciones-y-financiación-con-garantías",
        dict(garantia_elegible=None, deuda=None, caida_garantia_pct=None, ltv_max_pct=None), pignoracion,
        "Usa garantía después de aplicar los descuentos del contrato. Introduce el límite contractual de deuda sobre garantía.",
    ),
    "call": Regla(
        "Punto de equilibrio de una call comprada", "../otros-activos.md#opciones-arbitraje-y-productos-con-protección",
        dict(strike=None, prima_por_unidad=None, multiplicador=None, subyacente_al_vencimiento=None), call,
        "Resultado al vencimiento, antes de costes. La prima se indica por unidad del subyacente.",
    ),
}


def aplicar(nombre, datos):
    regla = REGLAS[nombre]
    if not isinstance(datos, dict):
        raise ValueError("Cada comprobación debe recibir un objeto JSON.")
    desconocidos = datos.keys() - regla.campos.keys()
    if desconocidos:
        raise ValueError("Campos desconocidos: " + ", ".join(sorted(desconocidos)))
    faltan = [
        campo for campo in regla.campos
        if datos.get(campo) is None and campo not in regla.opcionales.split()
    ]
    if faltan:
        raise DatosInsuficientes("Faltan: " + ", ".join(faltan))
    return regla.operar(datos)
