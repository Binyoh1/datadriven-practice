WITH product_summary AS (
  SELECT
    p.product_id,
    p.product_name,
    p.in_stock,
    MAX(transaction_date) max_date
  FROM products p
  LEFT JOIN transactions t ON p.product_id = t.product_id
  GROUP BY 
    p.product_id,
    p.product_name,
    p.in_stock
)
SELECT 
  product_id,
  product_name
FROM product_summary
WHERE in_stock
  OR max_date > (
    SELECT CURRENT_DATE() - INTERVAL '7 days'
    FROM transactions
  )
