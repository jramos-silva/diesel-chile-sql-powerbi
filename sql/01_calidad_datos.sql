-- Precios que se alejan más de 25 % de la mediana nacional del mismo mes y combustible.
WITH ordenados AS (
    SELECT fecha, combustible, precio,
           ROW_NUMBER() OVER (PARTITION BY fecha, combustible ORDER BY precio) AS n,
           COUNT(*) OVER (PARTITION BY fecha, combustible) AS total
    FROM precios
),
mediana AS (
    SELECT fecha, combustible, AVG(precio) AS mediana
    FROM ordenados
    WHERE n IN ((total + 1) / 2, (total + 2) / 2)
    GROUP BY fecha, combustible
)
SELECT p.fecha, p.region, p.combustible, p.precio,
       ROUND(m.mediana, 1) AS mediana_nacional,
       ROUND(100.0 * (p.precio / m.mediana - 1), 1) AS desvio_pct
FROM precios p
JOIN mediana m USING (fecha, combustible)
WHERE ABS(p.precio / m.mediana - 1) > 0.25
  AND p.fecha >= '2020-01-01'
ORDER BY p.fecha DESC, desvio_pct DESC;
