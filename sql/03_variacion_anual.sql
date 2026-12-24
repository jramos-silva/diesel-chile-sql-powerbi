-- Diésel: último mes contra el mismo mes del año anterior.
WITH serie AS (
    SELECT region, fecha, precio,
           LAG(precio, 12) OVER (PARTITION BY region ORDER BY fecha) AS hace_un_ano,
           LAG(fecha, 12) OVER (PARTITION BY region ORDER BY fecha) AS fecha_anterior
    FROM precios
    WHERE combustible = 'diesel'
)
SELECT region, precio, hace_un_ano,
       ROUND(100.0 * (precio / hace_un_ano - 1), 1) AS variacion_pct
FROM serie
WHERE fecha = (SELECT MAX(fecha) FROM precios)
  AND fecha_anterior = DATE(fecha, '-12 months')  -- LAG cuenta filas: sin esto un mes faltante corre la comparación
ORDER BY variacion_pct DESC;
