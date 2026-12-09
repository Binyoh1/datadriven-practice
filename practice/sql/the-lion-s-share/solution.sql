SELECT 
  p.category,
  SUM(t.total_amount) AS total_revenue,
  COUNT(transaction_id) AS transaction_count
FROM products p
JOIN transactions t ON p.product_id = t.product_id
GROUP BY p.category
ORDER BY total_revenue DESC
