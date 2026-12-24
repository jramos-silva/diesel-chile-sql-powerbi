"""Pasa el Excel de la CNE (una hoja por combustible, una columna por región) a una tabla larga."""
import csv
import datetime
import sqlite3

import openpyxl

COMBUSTIBLES = {"Gasolina 93": "gasolina_93", "Gasolina 95": "gasolina_95",
                "Gasolina 97": "gasolina_97", "Diesel": "diesel", "Kerosene": "kerosene"}
# número de región tal como viene en la planilla
REGIONES = {13: ("Metropolitana", 7), 15: ("Arica y Parinacota", 1), 1: ("Tarapacá", 2),
            2: ("Antofagasta", 3), 3: ("Atacama", 4), 4: ("Coquimbo", 5), 5: ("Valparaíso", 6),
            6: ("O'Higgins", 8), 7: ("Maule", 9), 16: ("Ñuble", 10), 8: ("Biobío", 11),
            9: ("La Araucanía", 12), 14: ("Los Ríos", 13), 10: ("Los Lagos", 14),
            11: ("Aysén", 15), 12: ("Magallanes", 16)}


def nombre_combustible(hoja):
    for clave, nombre in COMBUSTIBLES.items():
        # "Petróleo Diesel" y "Kerosene Doméstico" traen más palabras
        if clave in hoja:
            return nombre
    return None


def filas_de_hoja(filas):
    """Entrega (fecha, numero_region, precio). ND, NE y errores de Excel se descartan."""
    columnas = None
    for fila in filas:
        numeros = {i: v for i, v in enumerate(fila) if isinstance(v, int) and v in REGIONES}
        if columnas is None:
            if len(numeros) >= 10:
                columnas = numeros
            continue
        fecha = fila[1]
        if not isinstance(fecha, datetime.datetime):
            continue
        for i, region in columnas.items():
            precio = fila[i] if i < len(fila) else None
            if isinstance(precio, (int, float)) and precio > 0:
                yield datetime.date(fecha.year, fecha.month, 1), region, round(float(precio), 1)


def leer_excel(ruta):
    libro = openpyxl.load_workbook(ruta, read_only=True, data_only=True)
    for hoja in libro:
        combustible = nombre_combustible(hoja.title)
        if combustible:
            for fecha, region, precio in filas_de_hoja(hoja.iter_rows(values_only=True)):
                nombre, orden = REGIONES[region]
                yield fecha.isoformat(), nombre, orden, combustible, precio


def guardar(filas, ruta_db, ruta_csv):
    db = sqlite3.connect(ruta_db)
    db.execute("DROP TABLE IF EXISTS precios")
    db.execute("CREATE TABLE precios (fecha TEXT, region TEXT, orden INTEGER, combustible TEXT, "
               "precio REAL, PRIMARY KEY (fecha, region, combustible))")
    db.executemany("INSERT INTO precios VALUES (?,?,?,?,?)", filas)
    db.commit()
    with open(ruta_csv, "w", encoding="utf-8", newline="") as fh:
        escritor = csv.writer(fh)
        escritor.writerow(["fecha", "region", "orden", "combustible", "precio"])
        escritor.writerows(db.execute("SELECT * FROM precios ORDER BY fecha, orden, combustible"))
    return db
