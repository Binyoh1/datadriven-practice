WITH joined AS (
  SELECT 
    DISTINCT p.product_name,
    AVG(t.total_amount) OVER(PARTITION BY p.product_id) AS product_avg,
    AVG(t.total_amount) OVER(PARTITION BY p.category) AS category_avg
  FROM products p
  INNER JOIN transactions t ON p.product_id = t.product_id
)
SELECT 
  *
FROM joined
WHERE product_avg > category_avg
ORDER BY product_avg;
