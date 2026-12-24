"""Carga el Excel de la CNE en SQLite y corre las consultas de sql/."""
import glob
import os

from precios.cargar import guardar, leer_excel

AQUI = os.path.dirname(os.path.abspath(__file__))


def tabla(cursor):
    columnas = [c[0] for c in cursor.description]
    lineas = ["| " + " | ".join(columnas) + " |", "|" + "---|" * len(columnas)]
    lineas += ["| " + " | ".join(str(v) for v in fila) + " |" for fila in cursor]
    return "\n".join(lineas) + "\n"


def main():
    excel = sorted(glob.glob(os.path.join(AQUI, "datos", "cne_precios_*.xlsx")))[-1]
    db = guardar(leer_excel(excel), os.path.join(AQUI, "datos", "precios.db"),
                 os.path.join(AQUI, "datos", "precios.csv"))
    for ruta in sorted(glob.glob(os.path.join(AQUI, "sql", "*.sql"))):
        nombre = os.path.splitext(os.path.basename(ruta))[0]
        with open(ruta, encoding="utf-8") as fh:
            resultado = tabla(db.execute(fh.read()))
        with open(os.path.join(AQUI, "resultados", nombre + ".md"), "w", encoding="utf-8") as fh:
            fh.write(resultado)
        print(f"== {nombre}\n{resultado[:2200]}")
    print(db.execute("SELECT COUNT(*), MIN(fecha), MAX(fecha), COUNT(DISTINCT region) FROM precios").fetchone())


if __name__ == "__main__":
    main()
