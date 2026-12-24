-- Diésel: cuánto más caro o barato es cada región que la Metropolitana, promedio de los últimos 12 meses.
WITH ultimos AS (
    SELECT * FROM precios
    WHERE combustible = 'diesel'
      AND fecha > DATE((SELECT MAX(fecha) FROM precios), '-12 months')
)
SELECT u.region,
       ROUND(AVG(u.precio), 1) AS precio_promedio,
       ROUND(AVG(u.precio - rm.precio), 1) AS brecha_con_rm,
       COUNT(*) AS meses
FROM ultimos u
JOIN ultimos rm ON rm.fecha = u.fecha AND rm.region = 'Metropolitana'
GROUP BY u.region
ORDER BY brecha_con_rm DESC;
