SELECT 
  p.product_name,
  COALESCE(SUM(t.total_amount), 0) AS electronics_total
FROM products p
LEFT JOIN transactions t ON p.product_id = t.product_id
  AND p.category = 'Electronics'
GROUP BY p.product_name
ORDER BY 
  electronics_total DESC,
  p.product_name
