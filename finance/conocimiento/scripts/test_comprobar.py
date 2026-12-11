import json
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path

from reglas_inversion import DatosInsuficientes, aplicar


CLI = Path(__file__).with_name("comprobar.py")


class ComprobarTest(unittest.TestCase):
    def test_compras_y_ventas_respetan_el_lado_del_libro_y_el_limite(self):
        datos = {
            "cantidad": 4, "mejor_comprador": 99, "mejor_vendedor": 101, "costes": 1,
        }
        casos = [
            ("compra", [{"precio": 102, "cantidad": 3}, {"precio": 101, "cantidad": 2}], 101, 2, 203),
            ("venta", [{"precio": 98, "cantidad": 3}, {"precio": 99, "cantidad": 2}], 98, 4, 393),
        ]
        for lado, niveles, limite, cantidad, neto in casos:
            with self.subTest(lado=lado):
                resultado = aplicar("orden", dict(datos, lado=lado, niveles=niveles, precio_limite=limite))
                self.assertEqual(resultado["horquilla_pct"], 2)
                self.assertEqual(resultado["cantidad_visible_ejecutable"], cantidad)
                self.assertEqual(resultado["importe_neto_estimado"], neto)

    def test_duracion_pide_sensibilidad_de_credito_si_hay_un_shock_de_spread(self):
        datos = {"duracion_tipos": 6, "tipos_pb": 0, "diferencial_pb": 300}
        with self.assertRaisesRegex(DatosInsuficientes, "duracion_credito"):
            aplicar("duracion", datos)
        resultado = aplicar("duracion", dict(datos, duracion_credito=6))
        self.assertEqual(resultado["variacion_precio_pct"], -18)

    def test_retornos_compuestos_y_maxima_caida(self):
        serie = [
            {"fecha": "2025-01-31", "fondo_pct": 20, "indice_pct": 10},
            {"fecha": "2025-02-28", "fondo_pct": -10, "indice_pct": 0},
        ]
        replica = aplicar("replica", {"periodos": serie, "periodos_por_anio": 12})
        self.assertEqual(replica["diferencia_acumulada_pp"], -2)
        self.assertGreater(replica["tracking_error_anualizado_pp"], replica["dispersion_muestral_por_periodo_pp"])
        with self.assertRaisesRegex(ValueError, "cronológicamente"):
            aplicar("replica", {"periodos": serie[::-1]})
        resultados = aplicar("resultados", {
            "periodos": [
                {"fecha": p["fecha"], "activo_pct": p["fondo_pct"], "referencia_pct": p["indice_pct"]}
                for p in serie
            ],
        })
        self.assertEqual(resultados["caida_maxima_activo_pct"], -10)

    def test_cada_regla_de_la_ficha_conserva_su_estado(self):
        ficha = {
            "activo": "Ejercicio",
            "comprobaciones": {
                "duracion": {"duracion_tipos": 6, "tipos_pb": 100, "diferencial_pb": 0},
                "ter": {},
                "call": {"strike": True, "prima_por_unidad": 2, "multiplicador": 1, "subyacente_al_vencimiento": 10},
            },
        }
        ejecucion = self.ejecutar("activo", "-", entrada=ficha)
        self.assertEqual(ejecucion.returncode, 2)
        salida = json.loads(ejecucion.stdout)["comprobaciones"]
        self.assertEqual(salida["duracion"]["estado"], "calculado")
        self.assertEqual(salida["ter"]["estado"], "datos_insuficientes")
        self.assertEqual(salida["call"]["estado"], "entrada_invalida")

    def test_consulta_de_fondo_fecha_y_comparacion_de_categoria(self):
        ejecucion = self.ejecutar("fondo", "ie00b03hd191", "--comparar", "IE0031786696", "--importe", "10000")
        self.assertEqual(ejecucion.returncode, 0)
        salida = json.loads(ejecucion.stdout)
        self.assertEqual(salida["fondo"]["isin"], "IE00B03HD191")
        self.assertIsNotNone(salida["fecha_captura"])
        coste = Decimal(salida["coste"]["resultado"]["coste_anual_estimado"])
        self.assertEqual(coste, Decimal(salida["fondo"]["ter"]) * 100)
        self.assertIn("categoria", salida["comparacion"]["diferencias_de_catalogo"])
        self.assertEqual(self.ejecutar("regla", "ter", "-", entrada={}).returncode, 1)

    @staticmethod
    def ejecutar(*args, entrada=None):
        return subprocess.run(
            [sys.executable, str(CLI), *args], input=json.dumps(entrada) if entrada is not None else None,
            capture_output=True, text=True, check=False,
        )
