SELECT country, segment, category,
       SUM(quantity * unit_price) AS total_revenue,
       COUNT(DISTINCT sale_id) AS orders,
       SUM(quantity) AS units
FROM silver_sales
GROUP BY country, segment, category;
