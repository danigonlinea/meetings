import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CARPETA = Path(__file__).resolve().parent
EJEMPLO = (CARPETA / "solapamiento-ejemplo.csv").read_text(encoding="utf-8")


class ExposicionTest(unittest.TestCase):
    def test_comprueba_exposicion_y_distingue_los_errores_de_entrada(self):
        casos = [
            (EJEMPLO, 0, "Después: 85 %"),
            (EJEMPLO, 0, "Límite de 80 %: superado"),
            (EJEMPLO.replace("50,100", "50,"), 1, "Datos insuficientes. Falta la exposición de S&P 500."),
            (EJEMPLO.replace("50,100", "50,0"), 0, "Después: 35 %"),
            (EJEMPLO.replace("50,100", "49,100"), 2, "los pesos deben sumar 100 %"),
            (EJEMPLO.replace("50,100", "50,101"), 2, "usa un porcentaje entre 0 y 100"),
        ]
        with tempfile.TemporaryDirectory() as carpeta:
            entrada = Path(carpeta) / "cartera.csv"
            for contenido, codigo, esperado in casos:
                with self.subTest(esperado=esperado):
                    entrada.write_text(contenido, encoding="utf-8")
                    resultado = subprocess.run(
                        [sys.executable, str(CARPETA / "exposicion.py"), str(entrada), "--limite", "80"],
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    self.assertEqual(resultado.returncode, codigo)
                    self.assertIn(esperado, resultado.stdout if codigo == 0 else resultado.stderr)
