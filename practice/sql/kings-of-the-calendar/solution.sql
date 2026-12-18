WITH product_ranking AS (
  SELECT 
    TO_CHAR(t.transaction_date, 'yyyy-MM') AS month,
    p.product_name,
    SUM(t.quantity) AS total_quantity
  FROM products p
  JOIN transactions t ON p.product_id = t.product_id
  WHERE p.in_stock
  GROUP BY 
    TO_CHAR(t.transaction_date, 'yyyy-MM'),
    p.product_name
)
SELECT 
  month,
  product_name,
  total_quantity,
  DENSE_RANK() OVER (
    PARTITION BY month
    ORDER BY total_quantity DESC
  ) AS product_rank
FROM product_ranking
QUALIFY product_rank <= 3
