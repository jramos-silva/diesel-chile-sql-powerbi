# How much does diesel cost by region?

[![CI](https://github.com/jramos-silva/diesel-chile-sql-powerbi/actions/workflows/ci.yml/badge.svg)](https://github.com/jramos-silva/diesel-chile-sql-powerbi/actions/workflows/ci.yml)

Retail fuel prices in Chile's 16 regions since 1994, using data published by the National Energy Commission (CNE). Python to load and clean, SQL for the questions and Power BI to explore it. Prices are in Chilean pesos (CLP).

![Power BI dashboard (in Spanish)](resultados/panel.png)

## What I found (data up to December 2026)

- **Diesel rose about 49% in 12 months** in the Metropolitan Region: from $979 to $1,459 per liter (47% on the average of all regions, which is what the dashboard shows).
- **A liter cost on average $141 more in Magallanes** than in the Metropolitan Region over the last 12 months; in Aysén, $124 more.
- **The source has odd values.** 93-octane gasoline in Valparaíso shows $2,403 in October 2026, 54% above the national median. In Ñuble, diesel in March 2025 is 43% higher. I did not delete or correct them: they are listed in [resultados/01_calidad_datos.md](resultados/01_calidad_datos.md) to be checked before concluding anything about those months.

## Queries

The queries and their results are written in Spanish.

| File | Question |
|---|---|
| [01_calidad_datos.sql](sql/01_calidad_datos.sql) | Which prices are too far from the national median? |
| [02_brecha_regional.sql](sql/02_brecha_regional.sql) | How much more expensive is each region than the Metropolitan Region? |
| [03_variacion_anual.sql](sql/03_variacion_anual.sql) | How much did the price change in 12 months? |

## Data

The liquid fuel prices spreadsheet from the [CNE hydrocarbon statistics](https://www.cne.cl/estadisticas/hidrocarburo/), as of 2026-12-07. A copy is in `datos/`. These are simple averages by region: they are not weighted by the liters each station sells.

## How to run it

With Python 3.12:

```bash
pip install -r requirements.txt
python ejecutar.py                          # builds datos/precios.db and precios.csv, and runs sql/
python -m unittest discover -s tests -t .   # tests
```

The dashboard is in [powerbi/DieselChile.pbip](powerbi/). It opens with Power BI Desktop and reads `datos/precios.csv` from this repository: press **Refresh** the first time.

## License

The code is MIT ([LICENSE](LICENSE)); the data belongs to the CNE.
