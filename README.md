# ¿Cuánto cuesta el diésel según la región?

[![CI](https://github.com/jramos-silva/diesel-chile-sql-powerbi/actions/workflows/ci.yml/badge.svg)](https://github.com/jramos-silva/diesel-chile-sql-powerbi/actions/workflows/ci.yml)

Precio al público de los combustibles en las 16 regiones de Chile, desde 1994, con los datos que publica la Comisión Nacional de Energía (CNE). Python para cargar y limpiar, SQL para las preguntas y Power BI para mirarlo.

## Lo que encontré (datos hasta diciembre de 2026)

- **El diésel subió cerca de un 49 % en 12 meses** en la Región Metropolitana: de $979 a $1.459 el litro (47 % en el promedio de las regiones, que es lo que muestra el panel).
- **Cargar en Magallanes costó en promedio $141 más por litro** que en la Metropolitana durante los últimos 12 meses; en Aysén, $124 más.
- **La fuente tiene datos raros.** La bencina 93 en Valparaíso aparece a $2.403 en octubre de 2026, 54 % sobre la mediana del país. En Ñuble, el diésel de marzo de 2025 está 43 % arriba. No los borré ni los corregí: quedan listados en [resultados/01_calidad_datos.md](resultados/01_calidad_datos.md) para revisarlos antes de concluir algo sobre esos meses.

![Panel de Power BI](resultados/panel.png)

## Consultas

| Archivo | Pregunta |
|---|---|
| [01_calidad_datos.sql](sql/01_calidad_datos.sql) | ¿Qué precios se alejan demasiado de la mediana del país? |
| [02_brecha_regional.sql](sql/02_brecha_regional.sql) | ¿Cuánto más cara es cada región que la Metropolitana? |
| [03_variacion_anual.sql](sql/03_variacion_anual.sql) | ¿Cuánto cambió el precio en 12 meses? |

## Datos

Planilla "precios de combustibles líquidos en el país" de [estadísticas de hidrocarburos de la CNE](https://www.cne.cl/estadisticas/hidrocarburo/), con corte 2026-12-07. Una copia está en `datos/`. Son promedios simples por región: no pesan por cuántos litros vende cada estación.

## Para correrlo

Con Python 3.12:

```bash
pip install -r requirements.txt
python ejecutar.py                          # arma datos/precios.db y precios.csv, y corre sql/
python -m unittest discover -s tests -t .   # pruebas
```

El panel está en [powerbi/DieselChile.pbip](powerbi/). Se abre con Power BI Desktop y lee `datos/precios.csv` desde este repositorio: hay que presionar **Actualizar** la primera vez.

## Licencia

El código es MIT ([LICENSE](LICENSE)); los datos son de la CNE.
