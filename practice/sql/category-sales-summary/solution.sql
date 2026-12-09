SELECT 
  p.category,
  COUNT(DISTINCT p.product_id) AS products_sold,
  SUM(t.total_amount) AS total_revenue
FROM products p
JOIN transactions t ON p.product_id = t.product_id
  AND p.in_stock
GROUP BY p.category
ORDER BY total_revenue DESC
