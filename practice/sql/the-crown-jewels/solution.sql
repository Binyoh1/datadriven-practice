WITH product_revenue AS (
  SELECT 
    p.product_name,
    SUM(t.total_amount) AS total_revenue,
    ROW_NUMBER() OVER (ORDER BY SUM(t.total_amount) DESC) AS ranking
  FROM products p
  JOIN transactions t USING(product_id)
  GROUP BY product_name
)
SELECT 
  product_name,
  total_revenue
FROM product_revenue
WHERE ranking <= 5;
