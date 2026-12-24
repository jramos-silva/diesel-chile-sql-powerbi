import datetime
import unittest

from precios.cargar import filas_de_hoja, nombre_combustible

ENCABEZADO = [None, None, 13, 15, 1, 2, 3, 4, 5, 6, 7, 16]


def fila(fecha, *precios):
    return [None, fecha, *precios]


class Carga(unittest.TestCase):
    def test_descarta_nd_ne_errores_y_vacios(self):
        datos = fila(datetime.datetime(2026, 12, 7, 23, 59, 59), 1000, "ND", "NE", "#DIV/0!", None, 0)
        salida = list(filas_de_hoja([ENCABEZADO, datos]))
        self.assertEqual(salida, [(datetime.date(2026, 12, 1), 13, 1000.0)])

    def test_ignora_lo_que_esta_antes_del_encabezado_y_las_filas_sin_fecha(self):
        salida = list(filas_de_hoja([[None, "FUENTE"], ENCABEZADO, [None, "Fecha", "ARICA"]]))
        self.assertEqual(salida, [])

    def test_nombre_de_hoja(self):
        self.assertEqual(nombre_combustible("Petróleo Diesel"), "diesel")
        self.assertIsNone(nombre_combustible("Hoja1"))


if __name__ == "__main__":
    unittest.main()
