import json
import unittest
from decimal import Decimal
from types import SimpleNamespace

from comprobar import ficha
from empresa import consulta_empresa, plantilla_empresa
from reglas_inversion import DatosInsuficientes


def proveedor(info):
    return lambda _: SimpleNamespace(
        get_info=lambda: info,
        get_balance_sheet=lambda **_: None,
        get_income_stmt=lambda **_: None,
        get_cash_flow=lambda **_: None,
    )


class EmpresaTest(unittest.TestCase):
    def test_retiene_moneda_de_la_cotizacion_y_datos_ausentes(self):
        datos = consulta_empresa("ABC.L", proveedor({
            "symbol": "ABC.L", "quoteType": "EQUITY", "currency": "GBp",
            "financialCurrency": "GBP", "regularMarketPrice": 720,
            "regularMarketTime": 1700000000, "bookValue": 3.2,
        }))
        self.assertEqual(datos["cotizacion"]["moneda"], "GBp")
        self.assertEqual(datos["cotizacion"]["fecha_utc"], "2023-11-14T22:13:20+00:00")
        self.assertIsNone(datos["ratios_yahoo"]["p_b"])
        self.assertEqual(datos["ratios_yahoo"]["valor_libros_por_accion"], Decimal("3.2"))
        self.assertIsNone(datos["ebitda_anual_aproximado"]["importe"])

    def test_distingue_clase_incorrecta_y_consulta_sin_datos(self):
        with self.assertRaisesRegex(ValueError, "Comprueba la clase"):
            consulta_empresa("AAA", proveedor({"symbol": "AAA-B"}))
        with self.assertRaises(DatosInsuficientes):
            consulta_empresa("AAA", proveedor({"symbol": "AAA"}))

    def test_la_plantilla_acepta_la_deuda_precargada_como_numero(self):
        datos = plantilla_empresa({
            "ticker": "AAA", "fuente": "https://finance.yahoo.com/quote/AAA/",
            "balance_reciente": {"periodo_yahoo": "2025-12-31", "deuda_total": Decimal("100.25")},
        })
        campos = datos["comprobaciones"]["caja-deuda"]
        self.assertIsNone(campos["ebitda_normalizado"])
        self.assertEqual(ficha(datos)["comprobaciones"]["caja-deuda"]["estado"], "datos_insuficientes")
        campos.update(caja_disponible=90, ebitda_normalizado=20, caja_operativa_neta_prevista=5, vencimientos_previstos=90)
        salida = ficha(json.loads(json.dumps(datos)))["comprobaciones"]["caja-deuda"]
        self.assertEqual(salida["estado"], "calculado")
        self.assertEqual(salida["resultado"]["deuda_neta"], Decimal("10.25"))
